#version 330
out vec4 frag;
uniform sampler2D wood,gear,layer;
uniform float t,yaw,pitch,roll,walk,bob,kick,aim,pan,ev;
uniform int post;
float rnd(vec2 a){vec3 b=fract(a.xyx*.1031);b+=dot(b,b.yzx+33.33);return fract((b.x+b.y)*b.z);}
mat2 rot(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
void main(){
 vec2 res=vec2(1920,1080),uv=gl_FragCoord.xy/res,p=(uv-.5)*vec2(1.77778,1.);float r=dot(p,p);
 if(post==1){
 vec2 st=.5+p*(.85+.139*r)/vec2(1.77778,1.); vec2 v=p*vec2(.5625,1.)*.0018*r;
 vec3 c=texture(layer,st).rgb;c.r=texture(layer,st+v).r;c.b=texture(layer,st-v).b;
 vec2 g=rot(.05*sin(6.*t)+.8*pan-.037*kick)*(p-vec2(-pan+.016*sin(6.*t)-.045*aim,.162-.063*aim-.045*kick+.013*sin(t*11.)+.49*(1.-smoothstep(2.68,3.54,t)+smoothstep(25.6,26.55,t))));
 vec2 guv=.5+g*vec2(.5625,1.)/(.83+.043*kick+.035*aim);vec4 gun=texture(gear,guv);
 if(guv.y<1.&&guv.y>0.&&guv.x>0.&&guv.x<1.) c=mix(c,gun.rgb*(.96+.1*sin(t*2.)+.08*sin(5.*t)),gun.a);
 c*=1.-.51*r; c+=(rnd(gl_FragCoord.xy+t*86.)-.5)*.032;frag=vec4(c,1);return;}
 p=rot(roll)*p;vec3 d=vec3(p,.70);d.yz=rot(-pitch)*d.yz;d.xz=rot(-yaw)*d.xz;
 float h=1.69+bob;vec2 cell=d.xz*h/max(.0001,d.y);vec2 q=cell/.84;vec2 w=abs(fract(q-.5)-.5)/max(fwidth(q),vec2(.0001));float l=min(w.x,w.y);float dist=length(cell);
 vec3 blue=vec3(.08,.68,1.);vec3 grid=vec3(.009,.019,.042)+vec3(.014,.066,.11)*exp(-abs(d.y)*8.);
 grid+=blue*(1.05*exp(-l*l*.52)+.14*exp(-l*.19))*exp(-dist*.055)*(1.-smoothstep(1.,3.,dist-2.-50.*min(1.,t)*t))*smoothstep(.0,.075,d.y);
 vec2 id=floor(gl_FragCoord.xy/24.);float a=rnd(id);float rad=length(p);float phase=min(t-.83-1.29*rad-.32*a-.35*(.5-p.y),29.33-t-1.63*rad-.51*a);
 float depth=13./(1.+.88*d.y);vec3 ray=normalize(d)*depth-vec3(.06*sin(t*6.)+.052*walk,bob*.56,walk*.76);
 vec2 tc=vec2(.762+atan(ray.x,ray.z)/6.283185,.5+asin(normalize(ray).y)/3.141593);
 vec3 c=texture(wood,tc,.73).rgb; vec2 smear=vec2(pan*.008,kick*.00063);c=(c*2.+texture(wood,tc+smear,.65).rgb+texture(wood,tc-smear,.65).rgb)*.25; c=(c-.36)*1.15+.31;c*=vec3(.84,.99,.89)*ev;c+=vec3(.016,.039,.056);
 float flare=exp(-3.*length(p-vec2(-.46-yaw,-.53+pitch)));c+=vec3(.94,1.,.68)*flare*.43;
 c=mix(grid,c,smoothstep(0.,.21,phase));c+=blue*exp(-abs(phase)*12.)*(.25+a);
 vec2 strip=vec2(floor(uv.x*290.),floor(uv.y*160.+t*(23.+43.*rnd(vec2(floor(uv.x*290.),0.)))));float b=rnd(strip);
 c+=blue*(b>.85?1.:.0)*exp(-abs(phase)*4.)*smoothstep(.0,.4,29.5-t);
 frag=vec4(c,1);
}
