from manim import *
from common import *
from symbols import *
from reactive_manim import *

class Introduction(DEScene):
    def construct(self):
        
        x, y, m, n, p, eq, z, f, g, dy, dx, sp, com, integ = symbols_introduction()

        # ---------  Title  ---------
        title = Text("Separation of Variables", font=LABEL_FONT).scale(1.5)

        self.play(Write(title), **RT)

        self.wait()

        self.clear_all()

        # ---------  AnimA: write equation  ---------
        mxy = Function(m, [x, com, y])
        nxy = Function(n, [x, com, y])

        a = MathTex(
            mxy, sp, dx, p, nxy, sp, dy,
            eq,
            z
        )

        self.play(Write(a), run_time=2)

        # ---------  AnimB1: separated variables  ---------
        self.play(
            a.animate.shift(UP * 0.7)
        )

        b, b_parts = self.substitute_write(
            lambda slot: [
                Function(f, slot[0]), sp, slot[1], p, Function(g, slot[2]), sp, slot[3],
                eq,
                z
            ],
            [
                [mxy.input[0], nxy.input[0]], 
                dx,  
                [mxy.input[2], nxy.input[2]], 
                dy  
            ],
            buff=DOWN * 0.7,
            write_time=2
        )

        # ---------  AnimB2: separable DE  ---------
        group = VGroup(a, b)

        self.play(
            group.animate.shift(DOWN * 0.5),
        )

        self.caption_box("separable DE", a, UP)

        # ---------  AnimC: integration  ---------
        integ_fxdx = MathTex(integ, b[0:2], dx)
        integ_gydy = MathTex(integ, b[4:6], dy)
        integ_z = MathTex(integ, b[8])

        c = MathTex(
            integ_fxdx, p, integ_gydy, 
            eq, 
            integ_z
        ).move_to(b)

        self.play(
            LaggedStart(
                TransformInStages.replacement_transform(
                    b, 
                    [c[0][1], c[2][1], c[4][1]], 
                    **RT
                ),
                AnimationGroup(
                    Write(integ_fxdx[0]),
                    Write(integ_gydy[0]),
                    Write(integ_z[0]),
                    **RT
                ),
                lag_ratio=0.5
            )
        )
        
        self.add(c)
        
        # ---------  AnimD: -> general solution  ---------
        ans = MathTex(r"\text{general solution}")

        d, ans, box = self.reveal_answer(c, [integ_fxdx, p, integ_gydy, eq, integ_z], ans)

        self.clear_all()

        self.wait()