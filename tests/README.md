# Five bench tests

Five small ways to ask your printer a specific question. Label the first sample before you make the second. They look surprisingly alike once they’re cold.

The models are already oriented for printing. Import in millimeters, choose your printer and material profile, then check the dimensions in preview. The files contain geometry only.

| File | Binder page | How to run it |
|---|---|---|
| [roof](roof.stl) | 45 | Compare two 46 × 38 × 8 mm slabs at different infill densities. Keep roof thickness and pattern fixed. |
| [bridge](bridge.stl) | 13, 45 | Print the 30 mm clear span without support. Inspect the first underside pass. |
| [echo](echo.stl) | 47 | Use the open square tower with a rear seam. Compare two outer-wall accelerations. |
| [patch](patch.stl) | 49 | Copy this square five times. The original height is 0.20 mm. Set Z size to your first layer height and confirm one layer in preview. |
| [fit](fit.stl) | 51 | Use a measured 6.00 mm pin. One, two, three and four notches identify 6.20, 6.40, 6.60 and 6.80 mm nominal holes respectively. Engagement is 5 mm. |

Want a different span or a larger pin? Change the dimension in the OpenSCAD source and export that part again. We checked the meshes for closed geometry. We haven’t run these prints on a machine.
