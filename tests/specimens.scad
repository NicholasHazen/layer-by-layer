// Select a specimen with openscad -D 'part="fit"' -o fit.stl specimens.scad
part="fit";
$fn=128;
pin=6;
layer=.2;
if(part=="fit") difference(){
  cube([60,20,5]);
  for(i=[0:3]) {
    translate([9+14*i,12,-1]) cylinder(h=7,d=pin+.2*(i+1));
    // Count notches from one to four along the front edge.
    for(j=[0:i]) translate([9+14*i+2.5*(j-i/2),0,-1]) cylinder(h=7,r=0.9);
  }
}
if(part=="patch") cube([20,20,layer]);
if(part=="echo") difference(){
  cube([35,35,22]);
  translate([1.6,1.6,-1]) cube([31.8,31.8,24]);
}
if(part=="roof") cube([46,38,8]);
if(part=="bridge") difference(){
  cube([45,12,12]);
  translate([7.5,-1,-1]) cube([30,14,11]);
}
