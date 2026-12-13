# Five bench tests

Slice these files in millimeters with your own printer and material profile. All lie in the intended orientation. Confirm dimensions in preview. These are geometric test models, with no machine commands.

| File | Binder page | How to run it |
|---|---|---|
| [roof](roof.stl) | 45 | Compare two 46 × 38 × 8 mm slabs at different infill densities. Keep roof thickness and pattern fixed. |
| [bridge](bridge.stl) | 13, 45 | Print the 30 mm clear span without support. Inspect the first underside pass. |
| [echo](echo.stl) | 47 | Use the open square tower with a rear seam. Compare two outer-wall accelerations. |
| [patch](patch.stl) | 49 | Copy this square five times. The original height is 0.20 mm. Set Z size to your first layer height and confirm one layer in preview. |
| [fit](fit.stl) | 51 | Use a measured 6.00 mm pin. One, two, three and four notches identify 6.20, 6.40, 6.60 and 6.80 mm nominal holes respectively. Engagement is 5 mm. |

The STL files were checked digitally for closed geometry. They have not been physically printed. To change a dimension, edit the OpenSCAD source and export the selected part again.
