#version 330
in vec3 point;in vec2 uv;in float shade;
uniform vec3 eye,angle;uniform float t;uniform int kind,passId;
out vec3 P,S;out vec2 T;out float tint;
mat2 rot(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
void main(){
 P=point;T=uv;tint=shade;
 if(kind==6)P.x+=uv.y*uv.y*(.031*sin(point.y+t*2.)+.013*cos(3.3*t+point.x));
 S=vec3((P.x+.58*P.z)/24.,(P.y-.37*P.z-14.)/25.,.5-P.z/40.);
 if(passId==1){gl_Position=vec4(S,1);return;}
 vec3 q=P-eye;q.xy=rot(angle.x)*q.xy;q.yz=rot(angle.y)*q.yz;q.xz=rot(-angle.z)*q.xz;
 gl_Position=vec4(q.x*.85,-q.z*1.51,q.y*1.002-.121,q.y);
}
