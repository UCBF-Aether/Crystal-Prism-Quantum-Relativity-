/* Crew 6047 equal-mass two-body AQUAL solver (symmetry-reduced).
   Units s=1,a0=1,GMtot=gN=1/r_s^2, eta=ge/a0. Two Plummer masses
   m=Mtot/2 at +-u/2, u in xz-plane. delta even in y always; even in x
   for theta=0,90 (symx). Domain x:[0,L] or [-L,L], y:[0,L], z:[-L,L].
   Phi=Phi_Nsoft+Phi_ext(-eta z)+delta;
   div(mu grad delta)=div((1-mu)gradPhi_N-mu gradPhi_ext),
   mu(x)=x/(1+x^(pi/2))^(2/pi). Anisotropic-monopole Dirichlet BC,
   Neumann symmetry planes (finite-volume half cells, volume-weighted PCG).
   Usage: solver r_s theta_deg h L eps eta mu1 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
static int Nd[3],symx; static double L,h,eps_,gN,eta_; static int mu1;
static double lo_[3];
static double *delta,*rhs,*diag,*muf[3],*Farr[3],*gd[3];
static double x1_[3],x2_[3],u_[3];
static size_t IDX(int i,int j,int k){return ((size_t)i*Nd[1]+j)*Nd[2]+k;}
static size_t FIDX(int dim,int i,int j,int k){
  if(dim==0)return ((size_t)i*Nd[1]+j)*Nd[2]+k;
  if(dim==1)return ((size_t)i*(Nd[1]-1)+j)*Nd[2]+k;
  return ((size_t)i*Nd[1]+j)*(Nd[2]-1)+k;}
static double mu_of(double x){if(mu1)return 1.0;return x/pow(1.0+pow(x,M_PI/2.0),2.0/M_PI);}
static void gradN(double px,double py,double pz,double g[3]){
  g[0]=g[1]=g[2]=0; double c[2][3]={{x1_[0],x1_[1],x1_[2]},{x2_[0],x2_[1],x2_[2]}};
  for(int m=0;m<2;m++){double dx=px-c[m][0],dy=py-c[m][1],dz=pz-c[m][2];
    double r2=dx*dx+dy*dy+dz*dz+eps_*eps_; double f=(gN/2.0)/(r2*sqrt(r2));
    g[0]+=f*dx;g[1]+=f*dy;g[2]+=f*dz;}}
static double delta_bc(double px,double py,double pz){
  /* linearised-EFE two-mass Green function minus Newtonian two-mass */
  double mue=mu_of(eta_);
  double Le=mu1?0.0:(2.0/M_PI)*pow(eta_,M_PI/2.0)/(1.0+pow(eta_,M_PI/2.0));
  double c[2][3]={{x1_[0],x1_[1],x1_[2]},{x2_[0],x2_[1],x2_[2]}}; double v=0;
  for(int m=0;m<2;m++){double dx=px-c[m][0],dy=py-c[m][1],dz=pz-c[m][2];
    v+=-(gN/2.0)/(mue*sqrt(1.0+Le)*sqrt(dx*dx+dy*dy+(1.0+Le)*dz*dz))
       +(gN/2.0)/sqrt(dx*dx+dy*dy+dz*dz+eps_*eps_);}
  return v;}
/* unknown index ranges: i in [ilo,Nd0-2] etc; ilo=0 if sym else 1 */
static int ilo_[3];
static void matvec(const double*x,double*out){
  int M0=Nd[0]-1-ilo_[0],M1=Nd[1]-1-ilo_[1],M2=Nd[2]-2;
  #pragma omp parallel for collapse(2) schedule(static)
  for(int a=0;a<M0;a++)for(int b=0;b<M1;b++)for(int c=0;c<M2;c++){
    int I=a+ilo_[0],J=b+ilo_[1],K=c+1; size_t id=((size_t)a*M1+b)*M2+c;
    double v=diag[IDX(I,J,K)]*x[id]; double ih2=1.0/(h*h);
    double wx=(symx&&I==0)?2.0:1.0, wy=(J==0)?2.0:1.0;
    if(a<M0-1)v-=wx*muf[0][FIDX(0,I,J,K)]*x[id+(size_t)M1*M2]*ih2;
    if(a>0)v-=wx*muf[0][FIDX(0,I-1,J,K)]*x[id-(size_t)M1*M2]*ih2;
    if(b<M1-1)v-=wy*muf[1][FIDX(1,I,J,K)]*x[id+M2]*ih2;
    if(b>0)v-=wy*muf[1][FIDX(1,I,J-1,K)]*x[id-M2]*ih2;
    if(c<M2-1)v-=muf[2][FIDX(2,I,J,K)]*x[id+1]*ih2;
    if(c>0)v-=muf[2][FIDX(2,I,J,K-1)]*x[id-1]*ih2;
    out[id]=v;}}
int main(int argc,char**argv){
  double r_s=atof(argv[1]),theta=atof(argv[2])*M_PI/180.0;
  h=atof(argv[3]); L=atof(argv[4]); eps_=atof(argv[5]); eta_=atof(argv[6]); mu1=atoi(argv[7]);
  double thdeg=atof(argv[2]); symx=(fabs(thdeg)<1e-9||fabs(thdeg-90)<1e-9);
  gN=1.0/(r_s*r_s); u_[0]=sin(theta);u_[1]=0;u_[2]=cos(theta);
  for(int d=0;d<3;d++){x1_[d]=0.5*u_[d];x2_[d]=-0.5*u_[d];}
  lo_[0]=symx?0:-L; lo_[1]=0; lo_[2]=-L;
  double hi_[3]={L,L,L};
  for(int d=0;d<3;d++)Nd[d]=(int)llround((hi_[d]-lo_[d])/h)+1;
  ilo_[0]=symx?0:1; ilo_[1]=0; ilo_[2]=1;
  size_t NN=(size_t)Nd[0]*Nd[1]*Nd[2];
  delta=calloc(NN,sizeof(double)); rhs=malloc(NN*sizeof(double)); diag=malloc(NN*sizeof(double));
  for(int d=0;d<3;d++)gd[d]=malloc(NN*sizeof(double));
  muf[0]=malloc((size_t)(Nd[0]-1)*Nd[1]*Nd[2]*sizeof(double)); Farr[0]=malloc((size_t)(Nd[0]-1)*Nd[1]*Nd[2]*sizeof(double));
  muf[1]=malloc((size_t)Nd[0]*(Nd[1]-1)*Nd[2]*sizeof(double)); Farr[1]=malloc((size_t)Nd[0]*(Nd[1]-1)*Nd[2]*sizeof(double));
  muf[2]=malloc((size_t)Nd[0]*Nd[1]*(Nd[2]-1)*sizeof(double)); Farr[2]=malloc((size_t)Nd[0]*Nd[1]*(Nd[2]-1)*sizeof(double));
  int M0=Nd[0]-1-ilo_[0],M1=Nd[1]-1-ilo_[1],M2=Nd[2]-2; size_t nn=(size_t)M0*M1*M2;
  double *x=malloc(nn*sizeof(double)),*r=malloc(nn*sizeof(double)),*z=malloc(nn*sizeof(double)),
         *p=malloc(nn*sizeof(double)),*Ap=malloc(nn*sizeof(double)),*b=malloc(nn*sizeof(double)),*wgt=malloc(nn*sizeof(double));
  for(int a=0;a<M0;a++)for(int bq=0;bq<M1;bq++)for(int c=0;c<M2;c++){
    double w=1; if(symx&&a+ilo_[0]==0)w*=0.5; if(bq+ilo_[1]==0)w*=0.5;
    wgt[((size_t)a*M1+bq)*M2+c]=w;}
  double change=0; int pic;
  for(pic=0;pic<40;pic++){
    #pragma omp parallel for collapse(2) schedule(static)
    for(int i=0;i<Nd[0];i++)for(int j=0;j<Nd[1];j++)for(int k=0;k<Nd[2];k++){
      int ip=i<Nd[0]-1?i+1:i,im=i>0?i-1:i,jp=j<Nd[1]-1?j+1:j,jm=j>0?j-1:j,kp=k<Nd[2]-1?k+1:k,km=k>0?k-1:k;
      gd[0][IDX(i,j,k)]=(symx&&i==0)?0:(delta[IDX(ip,j,k)]-delta[IDX(im,j,k)])/((ip-im)*h);
      gd[1][IDX(i,j,k)]=(j==0)?0:(delta[IDX(i,jp,k)]-delta[IDX(i,jm,k)])/((jp-jm)*h);
      gd[2][IDX(i,j,k)]=(delta[IDX(i,j,kp)]-delta[IDX(i,j,km)])/((kp-km)*h);}
    for(int dim=0;dim<3;dim++){
      int lim[3]={Nd[0],Nd[1],Nd[2]}; lim[dim]--;
      #pragma omp parallel for collapse(2) schedule(static)
      for(int a=0;a<lim[0];a++)for(int bb=0;bb<lim[1];bb++)for(int c=0;c<lim[2];c++){
        int idx[3]={a,bb,c}; double coord[3];
        for(int d=0;d<3;d++)coord[d]=lo_[d]+idx[d]*h; coord[dim]+=h/2;
        double g[3]; gradN(coord[0],coord[1],coord[2],g);
        int lo[3]={a,bb,c},hi[3]={a,bb,c}; hi[dim]++;
        double tot[3];
        for(int d=0;d<3;d++){double base=g[d]-(d==2?eta_:0.0);
          if(d==dim)tot[d]=base+(delta[IDX(hi[0],hi[1],hi[2])]-delta[IDX(lo[0],lo[1],lo[2])])/h;
          else tot[d]=base+0.5*(gd[d][IDX(lo[0],lo[1],lo[2])]+gd[d][IDX(hi[0],hi[1],hi[2])]);}
        double xm=sqrt(tot[0]*tot[0]+tot[1]*tot[1]+tot[2]*tot[2]);
        double mu=mu_of(xm); size_t fid=FIDX(dim,a,bb,c);
        muf[dim][fid]=mu; Farr[dim][fid]=(1.0-mu)*g[dim]-mu*(dim==2?-eta_:0.0);}}
    /* rhs/diag/b for unknowns */
    #pragma omp parallel for collapse(2) schedule(static)
    for(int a=0;a<M0;a++)for(int bq=0;bq<M1;bq++)for(int c=0;c<M2;c++){
      int I=a+ilo_[0],J=bq+ilo_[1],K=c+1; size_t id=((size_t)a*M1+bq)*M2+c;
      double wx=(symx&&I==0)?2.0:1.0, wy=(J==0)?2.0:1.0, ih2=1.0/(h*h);
      double rv=0,dv=0;
      /* x */
      rv-=wx*(Farr[0][FIDX(0,I,J,K)]-(I>0?Farr[0][FIDX(0,I-1,J,K)]:0.0))/h;
      dv+=wx*(muf[0][FIDX(0,I,J,K)]+(I>0?muf[0][FIDX(0,I-1,J,K)]:0.0))*ih2;
      rv-=wy*(Farr[1][FIDX(1,I,J,K)]-(J>0?Farr[1][FIDX(1,I,J-1,K)]:0.0))/h;
      dv+=wy*(muf[1][FIDX(1,I,J,K)]+(J>0?muf[1][FIDX(1,I,J-1,K)]:0.0))*ih2;
      rv-=(Farr[2][FIDX(2,I,J,K)]-Farr[2][FIDX(2,I,J,K-1)])/h;
      dv+=(muf[2][FIDX(2,I,J,K)]+muf[2][FIDX(2,I,J,K-1)])*ih2;
      diag[IDX(I,J,K)]=dv;
      double px=lo_[0]+I*h,py=lo_[1]+J*h,pz=lo_[2]+K*h;
      if(I==Nd[0]-2)rv+=wx*muf[0][FIDX(0,I,J,K)]*delta_bc(L,py,pz)*ih2;
      if(!symx&&I==1)rv+=muf[0][FIDX(0,0,J,K)]*delta_bc(-L,py,pz)*ih2;
      if(J==Nd[1]-2)rv+=wy*muf[1][FIDX(1,I,J,K)]*delta_bc(px,L,pz)*ih2;
      if(K==Nd[2]-2)rv+=muf[2][FIDX(2,I,J,K)]*delta_bc(px,py,L)*ih2;
      if(K==1)rv+=muf[2][FIDX(2,I,J,0)]*delta_bc(px,py,-L)*ih2;
      b[id]=rv; x[id]=delta[IDX(I,J,K)];}
    matvec(x,Ap); double bn=0,rz=0,rn0=0;
    for(size_t i=0;i<nn;i++){r[i]=b[i]-Ap[i];bn+=wgt[i]*b[i]*b[i];rn0+=wgt[i]*r[i]*r[i];}
    bn=sqrt(bn)+1e-30;
    for(int a=0;a<M0;a++)for(int bq=0;bq<M1;bq++)for(int c=0;c<M2;c++){
      size_t id=((size_t)a*M1+bq)*M2+c; z[id]=r[id]/diag[IDX(a+ilo_[0],bq+ilo_[1],c+1)]; p[id]=z[id]; rz+=wgt[id]*r[id]*z[id];}
    int cg=0;
    if(sqrt(rn0)/bn>=1e-12)for(cg=0;cg<4000;cg++){
      matvec(p,Ap); double pAp=0; for(size_t i=0;i<nn;i++)pAp+=wgt[i]*p[i]*Ap[i];
      double alpha=rz/pAp,rn=0;
      for(size_t i=0;i<nn;i++){x[i]+=alpha*p[i];r[i]-=alpha*Ap[i];rn+=wgt[i]*r[i]*r[i];}
      if(sqrt(rn)/bn<1e-9)break;
      double rz2=0;
      for(int a=0;a<M0;a++)for(int bq=0;bq<M1;bq++)for(int c=0;c<M2;c++){
        size_t id=((size_t)a*M1+bq)*M2+c; z[id]=r[id]/diag[IDX(a+ilo_[0],bq+ilo_[1],c+1)]; rz2+=wgt[id]*r[id]*z[id];}
      double beta=rz2/rz; for(size_t i=0;i<nn;i++)p[i]=z[i]+beta*p[i]; rz=rz2;}
    change=0;
    for(int a=0;a<M0;a++)for(int bq=0;bq<M1;bq++)for(int c=0;c<M2;c++){
      size_t id=((size_t)a*M1+bq)*M2+c; int I=a+ilo_[0],J=bq+ilo_[1],K=c+1;
      double old=delta[IDX(I,J,K)]; double nw=pic>2?0.6*x[id]+0.4*old:x[id];
      if(fabs(x[id]-old)>change)change=fabs(x[id]-old);
      delta[IDX(I,J,K)]=nw;}
    /* Dirichlet boundaries */
    for(int j=0;j<Nd[1];j++)for(int k=0;k<Nd[2];k++){
      delta[IDX(Nd[0]-1,j,k)]=delta_bc(L,lo_[1]+j*h,lo_[2]+k*h);
      if(!symx)delta[IDX(0,j,k)]=delta_bc(-L,lo_[1]+j*h,lo_[2]+k*h);}
    for(int i=0;i<Nd[0];i++)for(int k=0;k<Nd[2];k++)
      delta[IDX(i,Nd[1]-1,k)]=delta_bc(lo_[0]+i*h,L,lo_[2]+k*h);
    for(int i=0;i<Nd[0];i++)for(int j=0;j<Nd[1];j++){
      delta[IDX(i,j,Nd[2]-1)]=delta_bc(lo_[0]+i*h,lo_[1]+j*h,L);
      delta[IDX(i,j,0)]=delta_bc(lo_[0]+i*h,lo_[1]+j*h,-L);}
    fprintf(stderr,"pic %d change %.3g cg %d\n",pic,change,cg);
    if(change<1e-7)break;}
  for(int i=0;i<Nd[0];i++)for(int j=0;j<Nd[1];j++)for(int k=0;k<Nd[2];k++){
    int ip=i<Nd[0]-1?i+1:i,im=i>0?i-1:i,jp=j<Nd[1]-1?j+1:j,jm=j>0?j-1:j,kp=k<Nd[2]-1?k+1:k,km=k>0?k-1:k;
    gd[0][IDX(i,j,k)]=(symx&&i==0)?0:(delta[IDX(ip,j,k)]-delta[IDX(im,j,k)])/((ip-im)*h);
    gd[1][IDX(i,j,k)]=(j==0)?0:(delta[IDX(i,jp,k)]-delta[IDX(i,jm,k)])/((jp-jm)*h);
    gd[2][IDX(i,j,k)]=(delta[IDX(i,j,kp)]-delta[IDX(i,j,km)])/((kp-km)*h);}
  double acc[2][3]; double *pts[2]={x1_,x2_}; double *oth[2]={x2_,x1_};
  for(int m=0;m<2;m++){
    double *pt=pts[m]; double gdel[3]={0,0,0};
    /* mirror point into domain for extraction (symmetry): use |x|,|y| and sign flips */
    double q[3]={symx?fabs(pt[0]):pt[0],fabs(pt[1]),pt[2]};
    double fi[3]; int i0[3]; double fr[3];
    for(int d=0;d<3;d++){fi[d]=(q[d]-lo_[d])/h;i0[d]=(int)floor(fi[d]);fr[d]=fi[d]-i0[d];
      if(i0[d]>=Nd[d]-1){i0[d]=Nd[d]-2;fr[d]=1.0;}}
    for(int a=0;a<2;a++)for(int bb=0;bb<2;bb++)for(int c=0;c<2;c++){
      double w=(a?fr[0]:1-fr[0])*(bb?fr[1]:1-fr[1])*(c?fr[2]:1-fr[2]);
      for(int d=0;d<3;d++)gdel[d]+=w*gd[d][IDX(i0[0]+a,i0[1]+bb,i0[2]+c)];}
    if(symx&&pt[0]<0)gdel[0]=-gdel[0];
    if(pt[1]<0)gdel[1]=-gdel[1];
    double dv[3]; for(int d=0;d<3;d++)dv[d]=pt[d]-oth[m][d];
    double r2=dv[0]*dv[0]+dv[1]*dv[1]+dv[2]*dv[2]+eps_*eps_;
    for(int d=0;d<3;d++){
      double grad=(gN/2.0)*dv[d]/(r2*sqrt(r2))+(d==2?-eta_:0.0)+gdel[d];
      acc[m][d]=-grad;}}
  double arel[3]; for(int d=0;d<3;d++)arel[d]=acc[0][d]-acc[1][d];
  double dot=arel[0]*u_[0]+arel[1]*u_[1]+arel[2]*u_[2];
  double B=-dot/gN;
  double tx=arel[0]-dot*u_[0],ty=arel[1]-dot*u_[1],tz=arel[2]-dot*u_[2];
  double Bt=sqrt(tx*tx+ty*ty+tz*tz)/gN;
  printf("{\"r_s\":%.10g,\"theta_deg\":%.6g,\"h\":%.6g,\"L\":%.6g,\"eps\":%.6g,\"eta\":%.10g,\"mu1\":%d,\"B_two\":%.8f,\"Bt\":%.8f,\"picard\":%d,\"change\":%.3g}\n",
    r_s,thdeg,h,L,eps_,eta_,mu1,B,Bt,pic+1,change);
  return 0;}
