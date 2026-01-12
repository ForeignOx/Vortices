from manim import *
import numpy as np
from scipy.interpolate import RegularGridInterpolator




class Intro(ThreeDScene):
    def construct(self):
        text2 = Tex(r"Vortices are 2-Dimensional solutions to soliton equations").to_corner(UL)
        self.add_fixed_in_frame_mobjects(text2)
        self.remove(text2)
        self.set_camera_orientation(
            phi=65 * DEGREES,
            theta=-45 * DEGREES,
            zoom=1.2
        )

        rings = VGroup()

        num_rings = 80
        max_radius = 4
        depth = 3

        for i in range(num_rings):
            t = i / num_rings
            radius = max_radius * (1 - t)
            z = -depth * (t ** 1.3)

            ring = ParametricFunction(
                lambda u, r=radius, z=z, t=t: np.array([
                    r * np.cos(u + 6 * t),
                    r * np.sin(u + 6 * t),
                    z + 0.15 * np.sin(3 * u + 10 * t)
                ]),
                t_range=[0, TAU],
                color=interpolate_color(BLUE_D, WHITE, t),
                stroke_width=2
            )

            rings.add(ring)
        self.play(Write(text2),Create(rings))

        self.play(
            Rotate(
                rings,
                angle=TAU*2.5,
                
                axis=OUT,
                about_point=ORIGIN
            ),
            run_time = 12,
            rate_func=linear
        )
        
        self.play(FadeOut(text2,rings),run_time=0.3)


        text=Tex(r"In 3-Dimensions they can form a spaghetti of vortices").to_corner(UL)
        self.add_fixed_in_frame_mobjects(text)
        self.remove(text)
        self.set_camera_orientation(phi=65 * DEGREES, theta=30 * DEGREES)
        self.begin_ambient_camera_rotation(rate=0.08)

        axes = ThreeDAxes(
            x_range=[-5, 5],
            y_range=[-5, 5],
            z_range=[-5, 5],
        )
        self.play(Create(axes),Write(text))

        def phase_function(x, y, z):
            return np.sin(x + y + 0.5 * z)

        phase_surfaces = VGroup()

        z_slices = np.linspace(-4, 4, 7)

        for z0 in z_slices:
            surface = Surface(
                lambda u, v: np.array([
                    u,
                    v,
                    z0
                ]),
                u_range=[-4, 4],
                v_range=[-4, 4],
                resolution=(12, 12),
            )
            surface.set_style(
                fill_opacity=0.12,
                stroke_width=0
            )
            phase_value = np.sin(0.5 * z0)
            color = interpolate_color(BLUE, RED, (phase_value + 1) / 2)

            surface.set_style(
                fill_color=color,
                fill_opacity=0.12,
                stroke_width=0)  
            phase_surfaces.add(surface)

        self.play(FadeIn(phase_surfaces))


        # Time parameter for dynamics
        t_tracker = ValueTracker(0)


        def helix_1(u):
            t = t_tracker.get_value()
            return np.array([
                2 * np.cos(u + 0.5 * np.sin(t)),
                2 * np.sin(u),
                u / 1.5 + 0.5 * np.sin(t)
            ])

        def helix_2(u):
            t = t_tracker.get_value()
            return np.array([
                2 * np.cos(u + PI),
                -2 * np.sin(u + 0.3 * np.sin(t)),
                -u / 1.5
            ])

        def wavy_filament(u):
            t = t_tracker.get_value()
            return np.array([
                1.5 * np.sin(2 * u),
                1.5 * np.sin(u + t),
                u
            ])

        def trefoil(u):
            t = t_tracker.get_value()
            return np.array([
                (2 + np.cos(3 * u)) * np.cos(2 * u + 0.4 * np.sin(t)),
                (2 + np.cos(3 * u)) * np.sin(2 * u),
                np.sin(3 * u + t)
            ]) * 0.7

        curves = [
            always_redraw(lambda: ParametricFunction(
                helix_1, t_range=[-4, 4], color=BLUE)),
            always_redraw(lambda: ParametricFunction(
                helix_2, t_range=[-4, 4], color=RED)),
            always_redraw(lambda: ParametricFunction(
                wavy_filament, t_range=[-3, 3], color=GREEN)),
            always_redraw(lambda: ParametricFunction(
                trefoil, t_range=[0, TAU], color=PURPLE)),
        ]

        self.play(*[Create(c) for c in curves])
        self.wait(1)


        rings = VGroup()

        def make_rings(curve_func, u_vals, color):
            ring_group = VGroup()
            for u in u_vals:
                ring = Circle(radius=0.35, color=color, stroke_width=2)
                ring.rotate(PI / 2, axis=RIGHT)
                ring.move_to(curve_func(u))
                ring_group.add(ring)
            return ring_group

        rings.add(
            always_redraw(lambda: make_rings(helix_1, np.linspace(-3, 3, 8), BLUE_E)),
            always_redraw(lambda: make_rings(helix_2, np.linspace(-3, 3, 8), RED_E)),
            always_redraw(lambda: make_rings(wavy_filament, np.linspace(-2, 2, 7), GREEN_E)),
            always_redraw(lambda: make_rings(trefoil, np.linspace(0, TAU, 10), PURPLE_E)),
        )

        self.play(FadeIn(rings))
-
        self.play(
            t_tracker.animate.set_value(2 * PI),
            run_time=8,
            rate_func=linear
        )

        self.play(FadeOut(rings),*[Uncreate(c) for c in curves], FadeOut(phase_surfaces),Uncreate(axes),Unwrite(text))



class GaugedVSNot(ThreeDScene):
    def construct(self):
        self.set_camera_orientation(
            phi=65 * DEGREES,
            theta=-90 * DEGREES,
            zoom=0.90
        )
        text1 = Tex(r"There are two main ways of considering vortices,").to_corner(UL)
        text2 = Tex(r"global theory,").next_to(text1,DOWN).to_edge(LEFT)
        text3 = Tex(r"or gauged theory which is coupled with an EM field.").next_to(text2,RIGHT)
        self.add_fixed_in_frame_mobjects(text1,text2,text3)
        self.remove(text1,text2,text3)


        self.play(Write(text1))
        self.play(Write(text2))
        self.play(Write(text3))
        self.play(Unwrite(VGroup(text1,text2,text3)))


        axes_left = ThreeDAxes(
            x_range=[-4, 4, 1],
            y_range=[-4, 4, 1],
            z_range=[0, 3, 1],
        ).shift(LEFT * 4.2)

        axes_right = axes_left.copy().shift(RIGHT * 8.4)
        self.play(Create(axes_left), Create(axes_right))

        glob = Tex("Global vortices", font_size=28).to_corner(UL)
        gaug = Tex("Gauged vortices", font_size=28).to_corner(UR)


        self.add_fixed_in_frame_mobjects(glob,gaug)
        self.remove(glob,gaug)
        self.play(FadeIn(glob,gaug))


        t = ValueTracker(0)


        def vortex_pair(time, radius=1.8):
            return [
                np.array([ radius * np.cos(time), radius * np.sin(time)]),
                np.array([-radius * np.cos(time), -radius * np.sin(time)])
            ]


        def global_surface(u, v):
            z = 0
            for x0, y0 in vortex_pair(t.get_value()):
                r = np.sqrt((u - x0)**2 + (v - y0)**2) + 0.2
                z += np.log(1 + 1 / r)
            return np.array([u, v, z])

        global_surface_mob = always_redraw(
            lambda: Surface(
                global_surface,
                u_range=[-4, 4],
                v_range=[-4, 4],
                resolution=(12, 12),   
                fill_opacity=0.85,
                checkerboard_colors=[BLUE_E, BLUE_D],
            ).shift(LEFT * 4.2)
        )


        def gauged_surface(u, v):
            z = 0
            for x0, y0 in vortex_pair(t.get_value()):
                r = np.sqrt((u - x0)**2 + (v - y0)**2)
                z += np.exp(-r)
            return np.array([u, v, z])

        gauged_surface_mob = always_redraw(
            lambda: Surface(
                gauged_surface,
                u_range=[-4, 4],
                v_range=[-4, 4],
                resolution=(24, 24),   
                fill_opacity=0.85,
                checkerboard_colors=[RED_E, RED_D],
            ).shift(RIGHT * 4.2)
        )

        self.play(
            Create(global_surface_mob),
            Create(gauged_surface_mob),
            run_time=3
        )

        def magnetic_field_strength(u, v):
            B = 0
            for x0, y0 in vortex_pair(t.get_value()):
                r = np.sqrt((u - x0)**2 + (v - y0)**2)
                B += np.exp(-r)
            return B
        

        def magnetic_field_arrows():
            arrows = VGroup()
            grid = np.linspace(-3.5, 3.5, 9)  

            for x in grid:
                for y in grid:
                    B = magnetic_field_strength(x, y)
                    if B < 0.05:
                        continue  # demolish tiny arrows

                    z0 = gauged_surface(x, y)[2]
                    start = np.array([x, y, z0])
                    end   = np.array([x, y, z0 + 2 * B])

                    arrow = Arrow3D(
                        start=start,
                        end=end,
                        color=YELLOW,
                        thickness=0.02,
                    )
                    arrows.add(arrow)

            return arrows


        magnetic_field_mob = always_redraw(
            lambda: magnetic_field_arrows().shift(RIGHT * 4.2)
        )


        t.set_value(0)
        #self.add(magnetic_field_mob)
        self.play(Create(magnetic_field_mob))
        self.wait(1)

        self.play(
            t.animate.increment_value(2 * PI),
            run_time=4,
            rate_func=linear
        )
        #self.stop_ambient_camera_rotation()
        self.play(FadeOut(glob,gaug),Uncreate(VGroup(magnetic_field_mob,global_surface_mob,gauged_surface_mob,axes_left,axes_right)))




class GL(ThreeDScene):
    def construct(self):
        # Camera setup
        self.set_camera_orientation(
            phi=90 * DEGREES,
            theta=270 * DEGREES
        )
        

        axes = ThreeDAxes(
            x_range=[-4, 4, 1],
            y_range=[-4, 4, 1],
            z_range=[0, 1, 1],
            x_length=8,
            y_length=8,
            z_length=2.5,
        ).shift(RIGHT*3+DOWN*2)
        # Define f: R+ -> R+
        def f(x):
            return np.exp(-x)*np.sin(3*x)

        
        curve = ParametricFunction(
            lambda t: np.array([t, 0, f(t)]),
            t_range=[0, 4],
            color=YELLOW,
            stroke_width=6,
        ).shift(RIGHT*3+DOWN*2)


        sweep_angle = ValueTracker(0)

        # Surface created by sweeping the curve
        surface = always_redraw(
            lambda: Surface(
                lambda u, v: np.array([
                    u * np.cos(v),  # x
                    u * np.sin(v),  # y
                    f(u),           # z
                ]),
                u_range=[0, 4],
                v_range=[0, sweep_angle.get_value()],
                resolution=(24, 48),
                fill_opacity=0.8,
                checkerboard_colors=[GREEN_D, GREEN_E],
            ).shift(3*RIGHT+DOWN*2)
        )

        



        eq1 = MathTex(r"\phi(x)\mapsto e^{i\alpha}\phi(x)").shift(LEFT*4)
        eq2 = MathTex(r"V=\int \frac{1}{2} \nabla \overline{\phi}\cdot\nabla\phi+U(\overline{\phi}\phi) ~ d^2x").shift(DOWN*0.3)
        eq2copy = MathTex(r"V=\int \frac{1}{2} \nabla \overline{\phi}\cdot\nabla\phi+U(\overline{\phi}\phi) ~ d^2x").shift(DOWN*2.2)
        eq3 = MathTex(r"V = \int \frac{1}{2} \nabla \overline{ e^{i\alpha}  \phi}\cdot\nabla  e^{i\alpha}  \phi+U(\overline{ e^{i\alpha}  \phi} e^{i\alpha}  \phi) ~d^2x").shift(DOWN*2.5)
        eq3t = MathTex(r"V= \int \frac{1}{2}  e^{-i\alpha}  e^{i\alpha} \nabla \overline{\phi}\cdot\nabla \phi + U(e^{-i\alpha} e^{i\alpha} \overline{ \phi} \phi) ~d^2x").shift(DOWN*2.5)
        eq4 = MathTex(r"\nabla ^2\phi-2U'(\phi \overline{\phi})\phi =0\iff \nabla ^2\overline{\phi}-2U'(\phi \overline{\phi})\overline{\phi}=0 ")
        eq5 = MathTex(r"\nabla ^2\phi-2U'(|\phi|^2)\phi =0\iff \nabla ^2\overline{\phi}-2U'(|\phi|^2)\overline{\phi}=0 ")
        arrow =  MathTex(r"\mapsto").scale(2).rotate(3*PI/2).shift(DOWN*1.3)
        text1 = Tex(r"We focus on static fields in the global theory").to_corner(UL)
        text2 = Tex(r"We study these by looking at functions of their energy,",font_size=35).next_to(text1,DOWN).to_edge(LEFT)
        text3 = Tex(r"known as Ginzburg-Landau functions",font_size=35).next_to(text2,DOWN).to_edge(LEFT)
        text4 = Tex(r"These are invariant under rotation:",font_size=35).next_to(text3,DOWN).to_edge(LEFT)
        text5 = Tex(r"By varying $V$ with respect to $\phi$ and $\overline{\phi}$, we obtain field equations:",font_size=35).next_to(text1,DOWN).to_edge(LEFT)
        self.add_fixed_in_frame_mobjects(eq1,text1,text2,text3,text4,text5,arrow,eq3t,eq2copy)
        self.remove(eq1,text1,text2,text3,text4,text5,arrow,eq3t,eq2copy) 
        
        
        self.play(Write(text1))
        self.play(Write(text2))
        self.play(Write(text3))
        self.play(Write(text4),Write(eq1))

            
        self.wait(1)
        self.play(Create(axes))
        self.wait(1)
        self.play(Create(curve))
        self.move_camera(theta=235*DEGREES,phi=60*DEGREES)
        eq2.apply_matrix(np.linalg.inv(self.camera.generate_rotation_matrix()))
        eq2copy.apply_matrix(np.linalg.inv(self.camera.generate_rotation_matrix()))
        eq3.apply_matrix(np.linalg.inv(self.camera.generate_rotation_matrix()))
        eq3t.apply_matrix(np.linalg.inv(self.camera.generate_rotation_matrix()))
        eq4.apply_matrix(np.linalg.inv(self.camera.generate_rotation_matrix()))
        eq5.apply_matrix(np.linalg.inv(self.camera.generate_rotation_matrix()))
        #self.ambient_camera_rotation()
        
        self.wait(0.5)

        self.add(surface)
        self.play(
            sweep_angle.animate.set_value(TAU),
            run_time=4,
            rate_func=smooth,
        )

        self.wait(2)
        self.play(FadeOut(axes,curve,surface))
        self.play(eq1.animate.shift(UP*0.8))
        self.play(Create(eq2))
        self.play(Create(arrow))
        self.play(Create(eq3))
        self.wait(2)
        self.play(Transform(eq3,eq3t))
        
        #self.remove(eq3)
        self.wait(3)
        self.play(Transform(eq3,eq2copy))
        self.wait(3)
        self.play(FadeOut(text2,text3,text4,eq1))
        self.play(Write(text5))
        self.play(FadeOut(eq2,eq3,arrow))
        self.play(Write(eq4))
        self.play(Transform(eq4,eq5),FadeIn(eq5))
        self.wait(2)
        self.remove(eq4)
        self.wait(1)
        self.play(Unwrite(eq5,text5,text1))


class what_is_U(Scene):
    def construct(self):
        def U(x):
            return (mu.get_value()+ nu.get_value() * x+ (lam.get_value() / 8) * x**2)
        def Us(x):
            return (mu.get_value()+ nu.get_value() * x**2+ (lam.get_value() / 8) * x**4)
        def Um(x):
            return (lam.get_value()/8*(mass.get_value()**2-x**2)**2)
        


        title = Tex(r"What is $U$?")
        Utext = MathTex(r"U(x)= \mu + \nu x+ \frac{\lambda}{8} x^2",
                        substrings_to_isolate=[r"\mu", r"\nu", "x"] )
        Utext.set_color_by_tex(r"\mu", RED)
        Utext.set_color_by_tex(r"\nu", BLUE)
        Utext[8][1].set_color(GREEN)
        Utextm = MathTex(r"U(|\phi|^2)= \frac{\lambda}{8} (m^2-|\phi|^2)^2",
                        substrings_to_isolate=[r"\mu", r"\nu", "x"] ).to_corner(UL).shift(0.5*DOWN)
        Utextm[0][8].set_color(GREEN)
        Utextm[0][12].set_color(PURPLE)

        Utextphi = MathTex(r"U(|\phi|^2)= \mu + \nu |\phi|^2 + \frac{\lambda}{8} |\phi|^4",
                        substrings_to_isolate=[r"\mu", r"\nu"]).to_corner(UL).shift(0.5*DOWN)
        Utextphi.set_color_by_tex(r"\mu", RED)
        Utextphi.set_color_by_tex(r"\nu", BLUE)
        Utextphi[4][5].set_color(GREEN)
        
        

        t = ValueTracker(0)
        mu = ValueTracker(0.5)
        nu = ValueTracker(1)
        lam = ValueTracker(1)
        mass=ValueTracker(1)

        self.add(t,mu,nu,lam,mass)     

        nu.add_updater(lambda m: m.set_value(np.cos(0.3*t.get_value())))
        mu.add_updater(lambda m: m.set_value(0.5+np.sin(t.get_value())))
        lam.add_updater(lambda m: m.set_value(1 + 4*np.sin(0.7* t.get_value())))
        mass.add_updater(lambda m: m.set_value(2.1+2*np.sin(0.5* t.get_value())))


        axes = Axes(
            x_range=[-5, 5, 1],
            y_range=[-5, 10, 1],
            x_length=8,
            y_length=6,
            y_axis_config={"numbers_to_include": np.arange(-4, 10, 2)},
            
            axis_config={"include_numbers": True},).to_edge(RIGHT)
        labels = axes.get_axis_labels(x_label=Tex(r"$x$"), y_label=Tex(r"$U$"))

        self.play(Write(title))
        self.play(title.animate.to_corner(UL))
        
        self.play(Create(Utext))
        self.play(Utext.animate.to_corner(UL).shift(0.5*DOWN))
        
        mutext = always_redraw(lambda: MathTex(r"\mu = ", f"{mu.get_value():.2f}",tex_to_color_map={r"\mu":RED}).shift(DOWN*1.5).to_edge(LEFT))
        nutext = always_redraw(lambda: MathTex(r"\nu = ", f"{nu.get_value():.2f}",tex_to_color_map={r"\nu":BLUE}).next_to(mutext,DOWN))
        lmtext = always_redraw(lambda: MathTex(r"\lambda = ", f"{lam.get_value():.2f}",tex_to_color_map={r"\lambda":GREEN}).next_to(nutext,DOWN))
        masstext = always_redraw(lambda: MathTex(r"m = ", f"{mass.get_value():.2f}",r">0",tex_to_color_map={r"m":PURPLE}).shift(DOWN*1.5).to_edge(LEFT))
        quad = always_redraw(
            lambda: axes.plot(
                U,
                x_range=[-5, 5],
                color=YELLOW,
            )
        )

        t.add_updater(lambda mobject, dt: mobject.increment_value(dt))
        self.play(FadeIn(mutext, nutext, lmtext),Create(axes),Create(labels),FadeIn(quad))
        
        self.wait(4)


        
        
        newaxes = Axes(
            x_range=[0, 4, 1],
            y_range=[-5, 10, 1],
            x_length=5,
            y_length=6,
            y_axis_config={"numbers_to_include": np.arange(-4, 10, 2)},
            
            axis_config={"include_numbers": True},).to_edge(RIGHT)
        newlabels = newaxes.get_axis_labels(x_label=Tex(r"$\phi$"), y_label=Tex(r"$U$"))
        quart = always_redraw(
            lambda: newaxes.plot(
                Us,

                x_range=[0, 4],
                color=YELLOW,
            )
        )
        self.play(Transform(Utext,Utextphi),Transform(axes,newaxes),Transform(labels,newlabels),ReplacementTransform(quad,quart))
        self.wait(6)
        lam.add_updater(lambda m: m.set_value(abs(1 + 4*np.sin(0.7* t.get_value()))))
        lmrestrict = MathTex(r">0").next_to(lmtext,RIGHT)
        self.play(FadeIn(lmrestrict))
        self.wait(4)
        nu.add_updater(lambda m: m.set_value(-abs(np.cos(0.3*t.get_value()))))
        nurestrict = MathTex(r"<0").next_to(nutext,RIGHT)
        self.play(FadeIn(nurestrict))
        self.wait(4)

        


        
        
        
        massquart = always_redraw(
            lambda: newaxes.plot(
                Um,
                x_range=[0, 4],
                color=YELLOW,
            )
        )
        self.play(Transform(Utext,Utextm),ReplacementTransform(quart,massquart),ReplacementTransform(VGroup(mutext,nutext,nurestrict),masstext),VGroup(lmtext,lmrestrict).animate.shift(UP))

        lmtext2 = always_redraw(lambda: MathTex(r"\lambda = ", f"{lam.get_value():.2f}",tex_to_color_map={r"\lambda":GREEN}).next_to(masstext,DOWN).to_edge(LEFT))
        lmrestrict2 = MathTex(r">0").next_to(lmtext2,RIGHT)
        self.remove(lmtext,lmrestrict)
        self.add(lmtext2,lmrestrict2)
        self.wait(5)
        self.play(FadeOut(lmtext2,lmrestrict2,masstext,axes,labels),Uncreate(VGroup(Utext,quart,title)))





class U_energy(Scene):
    def construct(self):
        text1 = Tex(r"Plugging back into our original energy equation:").to_corner(UL)
        self.play(Write(text1))
        v1 = MathTex(r"V=\frac{1}{2} \int \nabla \overline{\phi}\cdot\nabla\phi +{{ 2U }} ~ d^2x")
        v2= MathTex(r"V=\frac{1}{2} \int \nabla \overline{\phi}\cdot\nabla\phi + {{\frac{\lambda}{4}(m^2-|\phi|^2)^2}} ~ d^2x")
        self.play(Write(v1))
        self.play(Transform(v1,v2))
        self.wait(13)
        
        line1 = Arrow(UP, DOWN, path_arc=PI/2).shift(LEFT*4)
        text2 = Tex(r"Varying with respect to $\overline{\phi}$").to_corner(UL)
        eq1 = MathTex(r"\nabla^2 \phi+{{\frac{\lambda}{2}}}({{m^2}}-|\phi|^2)\phi=0").shift(DOWN) 
        eq2 = MathTex(r"\nabla^2 \phi+({{1}}-|\phi|^2)\phi=0")
        self.play(v1.animate.shift(UP),FadeIn(line1),Write(eq1),Transform(text1,text2))
        self.play(FadeOut(line1,v1),eq1.animate.shift(UP))
        self.wait(8)
        text3 = Tex(r"We get:").to_corner(UL)
        self.play(Transform(text1,text3),Transform(eq1,eq2))
        self.wait(4)
        self.play(Unwrite(text1),Uncreate(eq1))
        self.wait(1)

class basicSol(ThreeDScene):
    def construct(self):
        self.set_camera_orientation(
            phi=60 * DEGREES,
            theta=270 * DEGREES,
            zoom=0.5
        )
        text1 = Tex(r"In global Ginzburg-Landau model, the energies cannot be finite",font_size=35).to_corner(UL)
        text2 = Tex(r"We compensate by lookung for solutions with",font_size=35).next_to(text1,DOWN).to_edge(LEFT)
        text3 = Tex(r"logarithmically divergent energies",font_size=35).next_to(text2,DOWN).to_edge(LEFT)
        table = Table(
            [["Vortex","Antivortex","Multivortex"]],
            col_labels=[MathTex("N=1"),MathTex("N=-1"),MathTex("|N|>1")],
            row_labels=[Tex("Name")]

        ).scale(0.8)
        self.add_fixed_in_frame_mobjects(text1,text2,table,text3)
        self.remove(text1,text2,table,text3)
        self.play(Write(text1))
        self.play(Write(text2))
        self.play(Write(text3))
        self.play(Create(table))
        #self.add(table.to_edge(UP))
        self.play(FadeOut(text1,text2,text3))
        self.play(table.animate.to_edge(UP))
        self.wait(8)
        def f(x):
            return np.exp(-x)*np.sin(3*x)

        axes1 = ThreeDAxes(
            x_range=[-4, 4, 1],
            y_range=[-4, 4, 1],
            z_range=[0, 1, 1],
            x_length=8,
            y_length=8,
            z_length=2.5,
        ).shift(LEFT*9)
        
        vortex = ParametricFunction(
            lambda t: np.array([t, 0, f(t)]),
            t_range=[0, 4],
            color=YELLOW,
            stroke_width=6,
        ).shift(LEFT*9)


        sweep_angle1 = ValueTracker(0)

        # Surface created by sweeping the curve
        vortexsurface = always_redraw(
            lambda: Surface(
                lambda u, v: np.array([
                    u * np.cos(v),  # x
                    u * np.sin(v),  # y
                    f(u),           # z
                ]),
                u_range=[0, 4],
                v_range=[0, sweep_angle1.get_value()],
                resolution=(24, 48),
                fill_opacity=0.8,
                checkerboard_colors=[GREEN_D, GREEN_E],
            ).shift(LEFT*9)
        )



        axes2 = ThreeDAxes(
            x_range=[-4, 4, 1],
            y_range=[-4, 4, 1],
            z_range=[0, 1, 1],
            x_length=8,
            y_length=8,
            z_length=2.5,
        )
        
        antivortex = ParametricFunction(
            lambda t: np.array([t, 0, f(t)]),
            t_range=[0, 4],
            color=YELLOW,
            stroke_width=6,
        )


        sweep_angle2 = ValueTracker(0)

        # Surface created by sweeping the curve
        antivortexsurface = always_redraw(
            lambda: Surface(
                lambda u, v: np.array([
                    u * np.cos(v),  # x
                    u * np.sin(v),  # y
                    f(u),           # z
                ]),
                u_range=[0, 4],
                v_range=[0, -sweep_angle2.get_value()],
                resolution=(24, 48),
                fill_opacity=0.8,
                checkerboard_colors=[RED_D, RED_E],
            )
        )

        axes3 = ThreeDAxes(
            x_range=[-4, 4, 1],
            y_range=[-4, 4, 1],
            z_range=[0, 1, 1],
            x_length=8,
            y_length=8,
            z_length=2.5,
        ).shift(RIGHT*9)
        
        multivortex = ParametricFunction(
            lambda t: np.array([t, 0, f(t)]),
            t_range=[0, 4],
            color=YELLOW,
            stroke_width=6,
        ).shift(RIGHT*9)

        sweep_angle3 = ValueTracker(0)

        # Surface created by sweeping the curve
        multivortexsurface = always_redraw(
            lambda: Surface(
                lambda u, v: np.array([
                    u * np.cos(v),  # x
                    u * np.sin(v),  # y
                    f(u),           # z
                ]),
                u_range=[0, 4],
                v_range=[0, 3*sweep_angle3.get_value()],
                resolution=(24, 48),
                fill_opacity=0.8,
                checkerboard_colors=[BLUE_D, BLUE_E],
            ).shift(RIGHT*9)
        )
        arrow1 = CurvedArrow(start_point=(0,0,0),end_point=(3,0,1.5),angle = 45*DEGREES).next_to(multivortexsurface,IN).shift(IN*2+RIGHT*2.6)
        ntimes = Tex(r"$N$ times",font_size=30).shift(DOWN*1.9+RIGHT*6.3)
        self.add_fixed_in_frame_mobjects(ntimes)
        self.remove(ntimes)
        #.move_camera(theta=235*DEGREES,phi=60*DEGREES)
        self.play(Create(axes1))
        self.play(Create(vortex))
        #self.add(axes1,vortex)
        self.add(vortexsurface)
        self.play(
            sweep_angle1.animate.set_value(TAU),
            run_time=2,
            rate_func=smooth,
        )
        self.play(Create(axes2))
        self.play(Create(antivortex))
        #self.add(axes2,antivortex)
        self.add(antivortexsurface)
        self.play(
            sweep_angle2.animate.set_value(TAU),
            run_time=2,
            rate_func=smooth,
        )
        self.play(Create(axes3))
        self.play(Create(multivortex))
        self.add(multivortexsurface)
        #self.add(axes3,multivortex)
        self.play(
            sweep_angle3.animate.set_value(TAU),
            Create(arrow1),
            Write(ntimes),
            run_time=5,
            rate_func=smooth,
        )
        
        self.wait(1)
        self.play(FadeOut(axes1,axes2,axes3,vortex,antivortex,multivortex,vortexsurface,antivortexsurface,multivortexsurface,arrow1,ntimes),Uncreate(table))

class basicSol2(Scene):
    def construct(self):
        text1 = Tex(r"Since our solutions are circularly symmetric, we use polar coordinates,",font_size=35).to_corner(UL)
        text2 = Tex(r"we are looking for $\phi(r,\theta)$",font_size=35).next_to(text1,DOWN).to_edge(LEFT)
        text3 = Tex(r"We first consider a solution that is rotationally invariant, so",font_size=35).to_corner(UL)
        eq1 = MathTex(r"\phi(r,\theta)=\phi(r,\theta+\beta)")
        eq2 = MathTex(r"\implies \frac{\partial \phi}{\partial \theta}=0").next_to(eq1,DOWN)
        text31 = Tex(r"Which means that our $\phi$ is independent of $\theta$, so we can write it simply as $\phi(r)$",font_size=35).next_to(text3,DOWN).to_edge(LEFT)
        text4 = Tex(r"We also wish our solution to have reflectional symmetry, ",font_size=35).to_corner(UL)
        text41 = Tex(r"otherwise it would just be on the positive real line.",font_size=35).next_to(text4,DOWN).to_edge(LEFT)
        eq3 = MathTex(r"\phi(r,\theta)=\phi(r,-\theta)")
        text5 = Tex(r"Hence it is real and also has 0 winding number",font_size=35).next_to(text41,DOWN).to_edge(LEFT)
        text6 = Tex(r"Turning back to our Ginzburg Landau equation, we have:",font_size=35).to_corner(UL)
        eq4 = MathTex(r"V=\frac{1}{2}\int{{\nabla\overline{\phi}\cdot \phi}}+{{\frac{1}{2}(1-\overline{\phi}\phi)^2}}{{~d^2x}} ")
        eq5 = MathTex(r"V=\pi\int_0^\infty\left({{\left(\frac{d\phi}{dr}\right)^2}}+{{\frac{1}{2}(1-\phi^2)^2}}\right){{r~dr}}")
        text7 = Tex(r"Which turns into the variational equation:",font_size=35).next_to(text6,DOWN).to_edge(LEFT)
        eq6 = MathTex(r"\frac{d^2\phi}{dr^2}+\frac{1}{r}\frac{d\phi}{dr}+(1-\phi^2)\phi=0")
        text8 = Tex(r"The energy is minimised by the rather uninteresting solutions $\phi=\pm 1$",font_size=35).next_to(eq6,DOWN).to_edge(LEFT)
        text9 = Tex(r"To attempt to find other solutions, we turn to the finite difference model",font_size=35).next_to(text8,DOWN).to_edge(LEFT)

        number_plane = NumberPlane(
            x_range=(-6, 6, 1),
            y_range=(-6, 6, 1),
            x_length=7,
            y_length=7,
        )

        polar_plane = PolarPlane(size=7)

        axes1=Axes(x_range=[-6, 6, 1],
            y_range=[-1, 1, 1],
            x_length=10,
            y_length=4).shift(DOWN)
        
        curve1 = axes1.plot(lambda x: np.exp(-x)*np.sin(3*x),x_range=[0, 5.8, 0.01],color=BLUE_D,stroke_width=6)
        curve2 = axes1.plot(lambda x: np.exp(x)*np.sin(-3*x),x_range=[-5.8, 0.0, 0.01],color=BLUE_C,stroke_width=6)
        symline = DashedLine(DOWN*3,UP,color=YELLOW,stroke_width=6)
        self.play(Write(text1),Create(number_plane))
        self.play(Transform(number_plane,polar_plane))
        self.play(Write(text2))
        self.wait(1)
        self.play(Uncreate(number_plane),FadeOut(VGroup(text1,text2),shift=UP))
        self.play(Write(text3))
        self.play(Write(eq1))
        self.play(Write(eq2))
        self.play(Write(text31))
        self.wait(3)
        self.play(Unwrite(eq1),Unwrite(eq2),FadeOut(VGroup(text3,text31),shift=UP),run_time=0.3)
        self.play(Write(text4))
        self.play(Write(text41))
        self.play(Write(eq3))
        self.play(Write(text5))
        self.play(eq3.animate.shift(UP*1.5),Create(axes1))
        self.play(Create(curve1))
        curve3 = curve1.copy()
        self.play(Transform(curve3,curve2),Create(symline))   
        self.wait(2) 
        self.play(Uncreate(eq3),Uncreate(VGroup(axes1,curve1,curve3,symline)),FadeOut(VGroup(text4,text5,text41),shift=UP))
        self.play(Write(text6))
        self.play(Write(eq4))
        self.play(Transform(eq4,eq5))
        self.play(eq4.animate.shift(UP*2))
        text7.next_to(eq4,DOWN).to_edge(LEFT)
        self.play(Write(text7))
        self.play(Write(eq6))
        self.play(Write(text8))
        self.play(Write(text9))
        self.wait(3)
        self.play(Unwrite(VGroup(eq6,eq4)),FadeOut(VGroup(text9,text8,text7,text6)))


class finiteDiff1(ThreeDScene):
    def construct(self):
        # Define parameters
        h = PI /4 # Step size
        t = np.arange(0, 2*PI + h, h) # Numerical grid
        s0 = 0 # Initial Condition

        # Explicit Euler Method
        s = np.zeros(len(t))
        s[0] = s0
        s[1] = np.sin(h)


        for i in range(1, len(t) - 1):
            s[i + 1] = h**2*(s[i]-2*np.sin(t[i]))+2*s[i]-s[i-1]

    

        text1 = Tex(r"One can numerically solve differential equations",font_size=35).to_corner(UL)
        text2 = Tex(r"essentially by making great use of the approximations",font_size=35).next_to(text1,DOWN).to_edge(LEFT)
        app1 = MathTex(r"\frac{d}{dx}y(x)\approx \frac{y(x+\Delta x)-y(x+\Delta x)}{2\Delta x},~~ \frac{d^2}{dx^2}\approx \frac{y(x+\Delta x)-2y(x)+y(x-\Delta x)}{(\Delta x)^2}",font_size=40)
        
        text3 = Tex(r"So to solve a differential equation such as:",font_size=35).to_corner(UL)
        eq1 = MathTex(r"\frac{d^2y}{dx^2}-y+2\sin(x)=0")
        text4 = Tex(r"One can discretise the $x$-axis",font_size=35).next_to(text3,DOWN).to_edge(LEFT)
        text5 = Tex(r"And then use the approximation on each $x$ point",font_size=35).next_to(text3,DOWN).to_edge(LEFT)
        app2 = MathTex(r"\frac{y(x_{i+1})-2y(x_{i})+y(x_{i-1})}{(\Delta x)^2}-y(x_i)+2\sin(x_i)\approx 0",font_size=30).to_corner(UR)
        app3 = MathTex(r"y(x_{i+1}) \approx (\Delta x)^2 (y(x_i)-2\sin(x_i))+2y(x_i)-y(x_{i-1})",font_size=30).to_corner(UR)
        text6 = Tex(r"As we can see, this isn't the best method...",font_size=35).to_corner(UL)

        self.add_fixed_in_frame_mobjects(text1,text2,app1,text3,eq1,text4,text5,app2,app3,text6)
        self.remove(text1,text2,app1,text3,eq1,text4,text5,app2,app3,text6)
        self.play(Create(text1))
        self.play(Write(text2))
        self.play(Write(app1))
        self.wait(2)
        self.play(app1.animate.to_edge(DOWN),Unwrite(VGroup(text1,text2)))
        self.play(Write(text3))
        self.play(Write(eq1))
        self.wait(3)
        self.play(Write(text4),eq1.animate.to_corner(UR),Unwrite(text3))
        self.play(text4.animate.to_corner(UL),run_time=0.5)

        x_labels = [
                ""
                "\\Delta x", 
                "2\\Delta x",
                "3\\Delta x",
                "",
                "\\dots",
                "",
                "k \\Delta x"
            ]
        axes1 = ThreeDAxes(
            x_range=[0, 2*PI+2*h, h],
            y_range=[-1.5, 1.5, 0.5],
            z_range=[0, 4, 0.5],
            x_length=8,
            y_length=4,
            z_length=6,
            
        )
        x_tex_lables = VGroup(*[
                MathTex(t,font_size=28).next_to(axes1.x_axis.n2p(x),DOWN) for t,x in zip(x_labels,np.arange(h, 2*PI+h, h))
        ])
        
        self.play(Create(axes1),Create(x_tex_lables),run_time=0.5)
        
        self.play(Write(text5),run_time=0.5)
        self.play(Transform(eq1,app2))
        self.play(Transform(eq1,app3))

        line_graph = axes1.plot_line_graph(
                            x_values = t,
                            y_values = s,
                            line_color=BLUE,
                            vertex_dot_style={"stroke_width": 3, "fill_color": RED},
                            stroke_width = 4,
                        )
        self.play(Create(line_graph))

        curve = axes1.plot(lambda x: np.sin(x),x_range=[0, 2*PI, 0.01],color=RED,stroke_width=6)
        self.play(Create(curve))
        self.wait(3)
        self.play(Unwrite(VGroup(text4,text5,app1,eq1)),run_time=0.5)
        self.play(Write(text6))
        self.wait(3)
        self.play(FadeOut(axes1,x_tex_lables,curve,line_graph),Unwrite(text6),run_time=0.5)
        
        text7 = Tex(r"For certain equations, such as the ones we are dealing with, ",font_size=35).to_corner(UL)
        text72 = Tex(r"a better way of doing it is to actually make it more complex",font_size=35).next_to(text7,DOWN).to_edge(LEFT)
        text71 = Tex(r"and turn it into a partial differential equation",font_size=35).next_to(text72,DOWN).to_edge(LEFT)
        text8 = Tex(r"Instead of being equal to zero, we set our differential equation equal to $\frac{\partial y}{\partial t}$",font_size=35).next_to(text71,DOWN).to_edge(LEFT)
        eq11 = MathTex(r"{{ 0 }} = {{\frac{d^2y}{dx^2}}} {{-y+2\sin(x)}} ")
        eq4 = MathTex(r" {{\frac{\partial y}{\partial t}}} = {{\frac{\partial^2 y}{\partial x^2}}} {{-y+2\sin(x)}}")
        text9 = Tex(r"We then guess an initial solution and the equation will act like ",font_size=35).to_corner(UL)
        text10 = Tex(r"the heat equation and dissipate energy until the graph",font_size=35).next_to(text9,DOWN).to_edge(LEFT)
        text11 = Tex(r"settles to the solution, as this is when $\frac{\partial y}{\partial t}=0$",font_size=35).next_to(text10,DOWN).to_edge(LEFT)
        #text12 = Tex(r"",font_size=35).next_to(text11,DOWN).to_edge(LEFT)
        text13 = Tex(r"We do this numerically the same way, except this time we discretise",font_size=35).to_corner(UL)
        text14 = Tex(r"both space and time",font_size=35).next_to(text13,DOWN).to_edge(LEFT)
        app5 = MathTex(r"\frac{y_{i,j+1}-y_{i,j}}{\Delta t}\approx \frac{y_{i+1,j}-2y_{i,j}+y_{i-1,j}}{(\Delta x)^2}-y_{i,j}+2\sin(x_i) ",font_size=35).to_corner(UR).shift(DOWN)
        app6 = MathTex(r"y_{i,j+1}\approx y_{i,j} + \Delta t \left(\frac{y_{i+1,j}-2y_{i,j}+y_{i-1,j}}{(\Delta x)^2}-y_{i,j}+2\sin(x_i) \right)",font_size = 35).to_corner(UR).shift(DOWN)

        self.add_fixed_in_frame_mobjects(text7,text71,eq11,eq4,text9,text10,text11,text13,text14,app5,app6,text72)
        self.remove(text7,text71,eq11,eq4,text9,text10,text11,text13,text14,app5,app6,text72)
        self.play(Write(text7))
        self.play(Write(text72))
        self.play(Write(text71))
        self.play(Write(text8))
        self.play(Write(eq11))
        self.play(Transform(eq11,eq4))
        self.wait(3)
        self.play(Unwrite(VGroup(text7,text71,text8,text72)))
        self.play(FadeIn(axes1),Write(text9),eq11.animate.to_corner(UR).shift(DOWN))
        self.remove(eq11)
        self.add(eq4.to_corner(UR).shift(DOWN))
        self.play(Write(text10))
        self.play(Write(text11))
        #self.play(Write(text12))
        #self.add(axes1)
        #self.wait(1)
        curve2 = axes1.plot(lambda x: np.sin(2*x)-np.cosh(x-PI)/10,x_range=[0, 2*PI, 0.01],color=RED,stroke_width=6)
        self.move_camera(phi=-20*DEGREES,run_time=0.5)
        #self.add(curve2)
        #self.wait(1)
        self.play(Create(curve2),Unwrite(VGroup(text9,text10,text11)))
        self.play(Write(text13))
        self.play(Write(text14),run_time=0.7)
        self.wait(3)
        
        z_labels = [
                ""
                "\\Delta t", 
                "2\\Delta t",
                "3\\Delta t",
                "",
                "\\vdots",
                "",
                "k \\Delta t"
            ]
        z_tex_lables = VGroup(*[
                MathTex(t,font_size=28).next_to(axes1.z_axis.n2p(x),LEFT) for t,x in zip(z_labels,np.arange(0.5, 4.5, 0.5))
        ])
        self.play(Create(z_tex_lables),Transform(eq4,app5))
        self.wait(1)
        self.play(Transform(eq4,app6))
        self.wait(1)

        dx = 0.2
        xarr = np.arange(0,2*PI+dx,dx)
        dt = 0.01
        darr = np.arange(0,4+dt,dt)
        y = np.zeros((len(xarr),len(darr)))
        for i in range(len(xarr)):
            y[i,0] = np.sin(2*xarr[i])-np.cosh(xarr[i]-PI)/10

        for j in range(len(darr)-1):
            y[0,j] = 0
            y[-1,j] = 0
            for i in range(1,len(xarr)-1):
                y[i,j+1] = y[i,j] + dt * ((y[i+1,j] - 2*y[i,j] + y[i-1,j]) / dx**2- y[i,j]+ 2*np.sin(xarr[i]))
            y[0,j+1] = 0
            y[-1,j+1] = 0
            

        time_indices = np.arange(0, len(darr), 10)
        from scipy.interpolate import RegularGridInterpolator

        interp = RegularGridInterpolator((xarr, darr), y)


        def surface_func(u, v):
            i = int((u / (2*PI)) * (len(xarr) - 1))
            k = int(v)

            i = np.clip(i, 0, len(xarr) - 1)
            k = np.clip(k, 0, len(time_indices) - 1)

            j = time_indices[k]

            return axes1.c2p(u, y[i, j], darr[j])
        
    
        surf1 = Surface(
            lambda u, v: axes1.c2p(u, interp((u, v)), v),
            u_range=[dx, 2*PI-dx],
            v_range=[0, darr[-1]],
            resolution=(32, 32),
            fill_color=BLUE_D,
            fill_opacity=0.85,
        )
        #self.play(Create(surf1))
        self.play(Create(surf1))
        
        sin_curve = ParametricFunction(
            lambda t: axes1.c2p(t, np.sin(t), 4),
            t_range=[0, 2*PI],
            color=RED,
            stroke_width=4,
        )
        self.play(Create(sin_curve))
        self.wait(4)
        self.play(FadeOut(axes1,sin_curve,curve2,surf1,z_tex_lables),Unwrite(VGroup(text13,text14,eq4)),run_time=0.5)


class finiteDiff1end(Scene):
    def construct(self):
        text15 = Tex(r"For the equation we are dealing with, we can similarly discretise",font_size=35).to_corner(UL)
        text16 = Tex(r"and do the same procedure:",font_size=35).next_to(text15,DOWN).to_edge(LEFT)
        eq5 = MathTex(r"0=\frac{d^2\phi}{dr^2}+\frac{1}{r}\frac{d\phi}{dr}+(1-\phi^2)\phi")
        eq6 = MathTex(r"\frac{\partial \phi}{\partial t} =\frac{\partial^2\phi}{\partial r^2}+\frac{1}{r}\frac{\partial\phi}{\partial r}+(1-\phi^2)\phi",font_size=40)
        app7 = MathTex(r"\frac{\phi_{i,j+1}-\phi_{i,j}}{\Delta t}=\frac{\phi_{i+1,j}-2\phi_{i,j}+\phi_{i-1,j}}{(\Delta x)^{2}}+\frac{1}{r_{i}} \frac{\phi_{i+1,j}-\phi_{i-1,j}}{\Delta x}+(1-\phi_{i,j}^{2})\phi_{i,j}",font_size=35)
        app8 = MathTex(r"\phi_{i,j+1}=\phi_{i,j}+\Delta t\left( \frac{\phi_{i+1,j}-2\phi_{i,j}+\phi_{i-1,j}}{(\Delta x)^{2}}+\frac{1}{r_{i}} \frac{\phi_{i+1,j}-\phi_{i-1,j}}{\Delta x}+(1-\phi_{i,j}^{2})\phi_{i,j} \right)",font_size=35)
        
        self.play(Write(text15))
        self.play(Write(text16))
        self.play(Write(eq5))
        self.play(Transform(eq5,eq6))
        self.play(Transform(eq5,app7))
        self.play(Transform(eq5,app8))
        self.play(Unwrite(VGroup(text15,text16)))
        self.play(eq5.animate.to_edge(UP))
        self.wait(10)
     

        
class coolSolagain(Scene):
    def construct(self):
        text1 = Tex(r"A more interesting way to preserve rotational symmetry is to increase ",font_size=35).to_corner(UL)
        text11 = Tex(r"the winding number.",font_size=35).next_to(text1,DOWN).to_edge(LEFT)
        text2 = Tex(r"We can encode this mathematically by letting:",font_size=35).next_to(text11,DOWN).to_edge(LEFT)
        eq1 = MathTex(r"\phi(r,\theta)=\phi(r,\theta+2N\pi)")
        eq2 = MathTex(r"\implies \phi(r,\theta)=e^{iN\theta}\phi(r,0)").next_to(eq1,DOWN)
        text21 = Tex(r"So again we consider simply $\phi(r)=\phi(0)$",font_size=35).next_to(text2,DOWN).to_edge(LEFT)
        text3 = Tex(r"We return to our Ginzburg Landau energy equation, which this time is,",font_size=35).to_corner(UL)
        eq3 = MathTex(r"V=\frac{1}{2}\int{{\nabla\overline{\phi}\cdot \phi}}+{{\frac{1}{2}(1-\overline{\phi}\phi)^2}}{{~d^2x}}")
        eq4 = MathTex(r"V=\pi\int_0^\infty\left({{\left(\frac{d\phi}{dr}\right)^2+\frac{N^2}{r^2}\phi^2  }}+{{\frac{1}{2}(1-\phi^2)^2}}\right){{r~dr}}")
        text4 = Tex(r"Which reduces to the field equation:",font_size=35)
        eq5 = MathTex(r"\frac{d^2\phi}{dr^2}+\frac{1}{r}\frac{d\phi}{dr}-\frac{N^2}{r^2}\phi+(1-\phi^2)\phi=0")
        text5 = Tex(r"Which we give boundary conditions",font_size=35).next_to(eq5,DOWN).to_edge(LEFT)
        eq6 = MathTex(r"\phi(0,\theta)=0,~~\phi(\infty,\theta)=1").shift(DOWN*1.7)
        text6 = Tex(r"And again we have to return to our finite difference method to search for",font_size=35).next_to(eq6,DOWN).to_edge(LEFT)
        text7 = Tex(r"numerical solutions",font_size=35).next_to(text6,DOWN).to_edge(LEFT)

        self.play(Write(text1))
        self.play(Write(text11))
        self.play(Write(text2))
        self.play(Write(eq1))
        self.play(Write(eq2))
        self.play(Write(text21))
        self.wait(9)
        self.play(Unwrite(VGroup(eq1,eq2)),FadeOut(VGroup(text1,text2,text21,text11),shift=UP))
        self.play(Write(text3))
        self.play(Write(eq3))
        self.play(Transform(eq3,eq4))
        self.play(eq3.animate.shift(UP*2))
        text4.next_to(eq3,DOWN).to_edge(LEFT)
        self.play(Write(text4))
        self.play(Write(eq5))
        self.play(Write(text5))
        self.play(Write(eq6))
        self.play(Write(text6))
        self.play(Write(text7))
        self.wait(1)
        self.play(Unwrite(VGroup(eq3,eq5,eq6)),FadeOut(text3,text4,text5,text6,text7))


class finiteDiff2(Scene):
    def construct(self):
        text15 = Tex(r"Again, we set the equation equal to $\frac{\partial \phi}{\partial t}$:",font_size=35).to_corner(UL)
        eq5 = MathTex(r"0=\frac{d ^{2}\phi}{dr^{2}} + \frac{1}{r} \frac{d \phi}{dr} -\frac{N^{2}}{r^{2}}\phi+(1-\phi^{2})\phi",font_size=40)
        eq6 = MathTex(r"\frac{ \partial \phi }{ \partial r } =\frac{ \partial^{2}\phi }{ \partial r^{2} } +\frac{1}{r}\frac{ \partial \phi }{ \partial r } -\frac{N^{2}}{r^{2}}\phi+(1-\phi^{2})\phi",font_size=30)
        app7 = MathTex(r"\phi_{i,j+1}=\phi_{i,j}+\Delta t\left( \frac{\phi_{i+1,j}-2\phi_{i,j}+\phi_{i-1,j}}{(\Delta x)^{2}}+\frac{1}{r_{i}} \frac{\phi_{i+1,j}-\phi_{i-1,j}}{\Delta x} -\frac{N^{2}}{r_{i}^{2}} \phi_{i,j}  +(1-\phi_{i,j}^{2})\phi_{i,j} \right)",font_size=35)
    
        self.play(Write(text15))
        self.play(Write(eq5))
        self.play(Transform(eq5,eq6))
        self.play(Transform(eq5,app7))
        self.play(Unwrite(text15))
        self.play(eq5.animate.to_edge(UP))
        self.wait(10)