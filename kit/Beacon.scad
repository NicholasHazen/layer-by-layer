// Desk beacon. Dimensions in mm. Change these after printing Gauge.stl.
part="all"; // base, lid, gauge, all
led=5.3; screw=3.5; nutAF=5.8; nutDepth=2.7;
$fn=72;
module holes(){
 for(x=[7,57])translate([x,18,-1])cylinder(d=screw,h=24);
}
module base(){
 difference(){
  union(){
   difference(){
    cube([64,36,18]);
    translate([2.4,2.4,2.4])cube([59.2,31.2,20]);
    translate([28,32,13])cube([8,6,7]);
   }
   for(x=[7,57])translate([x,18,0])cylinder(d=12,h=18);
  }
  holes();
  for(x=[7,57])translate([x,18,-1])cylinder(d=nutAF/cos(30),h=nutDepth+1,$fn=6);
 }
}
module lid(){
 difference(){
  cube([64,36,2.4]); holes();
  translate([32,18,-1])cylinder(d=led,h=5);
 }
}
module gauge(){
 difference(){
  cube([52,13,2.4]);
  for(i=[0:2])translate([7+10*i,6.5,-1])cylinder(d=led-.2+i*.2,h=5);
  translate([36,6.5,-1])cylinder(d=screw,h=5);
  translate([45,6.5,-1])cylinder(d=nutAF/cos(30),h=5,$fn=6);
 }
}
if(part=="base"||part=="all")base();
if(part=="lid"||part=="all")translate([0,part=="all"?41:0,0])lid();
if(part=="gauge"||part=="all")translate([0,part=="all"?82:0,0])gauge();
