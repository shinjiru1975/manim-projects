from manim import *
from common import *
from symbols import *
from reactive_manim import *   

class Example2Scene2(DEScene):
    def construct(self):
        
        x, y1, y2, yp, wan, tu, z, p, mn, eq, dy, dx, sp, C, integ = symbols_main()
        x_con, eq1_con, wan_con, comma, y_con, eq2_con, z_con, semi = symbols_conditions()

        x.set_color(X_COLOR)
        y2.set_color(Y_COLOR)
        C.set_color(CONST_COLOR)
        
        ln1 = Function(r"\ln", [y2, p, wan])
        ans = MathTex(
            Term(x, tu), 
            eq, 
            y2, mn, ln1, p, C
        )
        conds = MathTex(
            sp, semi, sp, 
            x_con, eq1_con, wan_con, 
            comma, sp, 
            y_con, eq2_con, z_con
        )

        g_ans_ph = phantom(ans)
        g_cond_ph = phantom(conds)

        g = pin_top(
            MathTex(
                g_ans_ph, 
                g_cond_ph
        ))

        ans.move_to(g_ans_ph)
        conds.move_to(g_cond_ph)

        self.add(ans)
        self.add(conds)

        g = pin_top(
            MathTex(
                ans, conds
        ))

        ans_copy = ans.copy().next_to(g, DOWN, buff=0.8)

        self.play(TransformFromCopy(ans, ans_copy), **RT)

        # ---------  AnimH: x = 1 flies into x^2  ---------
        # used self.substitute helper
        h, h_parts = self.substitute(
            ans_copy,
            lambda slot: [Term(slot[0], tu, paren=True), g[0][1:7]],
            [wan_con], color=X_COLOR
        )
        
        #  ---------  AnimI: y = 0 flies into both y's  ---------
        i, i_parts = self.substitute(
            h,
            lambda slot: [
                h_parts[0], eq, Parentheses(slot[0]), mn,
                Function(ln1.function, [Parentheses(slot[1]), p, wan], paren=ln1.paren),
                g[0][5:7]
            ],
            [z_con, z_con], color=Y_COLOR
        )

        # ---------  AnimJ:solve for C  ---------
        cancel = cancel_slash(i[2:5])

        self.play(  
            Create(cancel),
            **RT,
        )

        j = MathTex(
            ans[6], eq, wan_con
        ).next_to(i, DOWN, buff=0.4); eq.save_y()

        j[2].set_color(CONST_COLOR)

        self.derive(i, j)

        # ---------  AnimK: put C back -> particular solution  ---------
        ans_copy2 = ans.copy().next_to(j, DOWN, buff=0.8)

        self.play(TransformFromCopy(ans, ans_copy2), **RT)

        k, k_parts = self.substitute_box(
            ans_copy2,
            lambda slot: [
                ans_copy[0:4], ln1, ans_copy[5], slot[0]
            ],
            [j[2]], 
        )
        k_box = self.last_box  

        self.caption("particular solution", k, DOWN)

        # ---------  New initial conditions: change only these three  ---------
        x_new = "5"
        y_new = "1"
        C_new = r"24+\ln(2)"

        # ---------  AnimL: x = 1, y = 0  ->  x = 5, y = 1  ---------
        payb_con_new, wan_con_new, C_new = MathTex(
            "5", "1", r"24+\ln(2)"
        )

        payb_con_new.set_color(X_COLOR)
        wan_con_new.set_color(Y_COLOR)
        C_new.set_color(CONST_COLOR)

        conds_new = MathTex(
            sp, semi, sp, 
            x_con, eq1_con, payb_con_new, 
            comma, sp, 
            y_con, eq2_con, wan_con_new
        ).move_to(conds)

        g_new = MathTex(
            ans,
            conds_new
        ).move_to(g)

        self.morph(g, g_new)

        # # ---------  AnimM: update the rows below  ---------
        i_new = MathTex(
            Term(payb_con_new, tu, paren=i[0].paren), 
            eq,
            Parentheses(wan_con_new, paren=i[2].paren),  mn, 
            Function(ln1.function, [Parentheses(wan_con_new, paren=i[4].input[0].paren), p, wan],  paren=ln1.paren), 
            g[0][5], C
        ).move_to(i)

        j_new = MathTex(
            C, eq, C_new
        ).move_to(j); eq.restore_y()

        k_new = MathTex(
            ans_copy[0:4], ln1, ans_copy[5], C_new
        ).move_to(k)
        k_box_new = answer_box(k_new)

        self.play(
            FadeOut(cancel),
            TransformInStages.replacement_transform(i, i_new),
            TransformInStages.replacement_transform(j, j_new),
            TransformInStages.replacement_transform(k, k_new),
            ReplacementTransform(k_box, k_box_new),
            **RT
        )

        self.clear_all()

        self.wait()