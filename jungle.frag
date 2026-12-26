#version 330
uniform sampler2DArray maps;uniform sampler2DShadow sun;
uniform vec3 eye;uniform int kind,passId;
in vec3 P,S;in vec2 T;in float tint;out vec4 frag;
float path(float y){return .88*sin(y*.43)-.35*sin(y*.83);}
float shadow(vec3 uv){float f=0.;for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++)f+=texture(sun,uv+vec3(i,j,0)*.00021);return f/9.;}
void main(){
 if(passId==1){if(kind==6&&P.z>3.6&&fract(sin(floor(P.x*1.8)*17.+floor(P.y*1.8)*113.+floor(P.z)*34.)*884.)<.91)discard;return;}
 vec3 view=eye-P;float depth=length(view);view=normalize(view);vec3 n=normalize(cross(dFdx(P),dFdy(P)));if(dot(n,view)<0.)n=-n;
 vec3 L=normalize(vec3(-.58,.37,1));float ao=1.;vec3 c;float gloss=0.;
 bool plant=kind>=5;
 if(kind==6){
  float w=abs(T.x-.5)*2.;float vein=sin(117.*(T.y-.115*w+.044*w*w));float k=sin(P.x*32.+P.y*21.+P.z*26.);
  c=mix(vec3(.068,.182,.083),vec3(.43,.59,.133),.22+.57*T.y+.1*vein+.055*k+.31*exp(-w*52.));
  c*=vec3(.91,1.,1.)*(1.-.28*w);ao=.5+.5*T.y;gloss=.33;
 }else{
  c=texture(maps,vec3(T,kind)).rgb;
  if(kind!=5){
   vec3 bump=texture(maps,vec3(T,kind+6)).xyz*2.-1.;
   if(kind==0){
    float d=abs(P.x-path(P.y));float blend=smoothstep(.49,1.58,d+.14*sin(8.*P.y)+.2*cos(7.*P.x));
    c=mix(c*.9,texture(maps,vec3(T,1)).rgb*vec3(.7,.89,.66),blend);
    bump=mix(bump,texture(maps,vec3(T,7)).xyz*2.-1.,blend);gloss=.42*(1.-blend);ao=1.-.48*blend;
   }
   if(kind==2){float moss=1.-smoothstep(.6,3.,P.z+.5*sin(5.*P.x+P.y*8.));c=mix(c*.74,texture(maps,vec3(T,4)).rgb*.69,moss);}
   if(kind==3)c*=vec3(.65,.74,.57);
   vec3 u=normalize(abs(n.z)<.92?cross(n,vec3(0,0,1)):cross(n,vec3(0,1,0)));n=normalize(n+bump.x*u*.67+bump.y*cross(n,u)*.67);
  }else c*=vec3(.76,1.,.69);
 }
 float shade=shadow(S*.5+.5-vec3(0,0,.00043));float ndl=dot(n,L);float diffuse=plant?.37+.63*abs(ndl):max(.0,ndl);
 vec3 ambient=vec3(.73,.87,.88)*(.86+.14*n.z)*ao;
 float spec=pow(max(0.,dot(n,normalize(view+L))),19.)*gloss;
 c=tint*c*(ambient+vec3(1.73,1.52,1.03)*shade*diffuse)+spec*(.2+shade);
 c+=vec3(.02,.04,.044);float mist=1.-exp(-.021*depth-.00071*depth*depth);
 vec3 haze=vec3(.53,.686,.694)+vec3(.5,.43,.25)*pow(max(0.,dot(-view,L)),3.);
 c=mix(c,haze,mist);frag=vec4(c,1);
}
