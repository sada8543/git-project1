from manim import *

class GeometryScene(Scene):
    def construct(self):
        # Title
        title = Text("Line, Ray, and Line Segment", font_size=36).to_edge(UP)
        self.play(Write(title))

        # --- Line ---
        line = Line(start=LEFT*3, end=RIGHT*3, color=BLUE)
        line_label = Text("Line", font_size=28).next_to(line, DOWN)
        self.play(Create(line), FadeIn(line_label))
        self.wait(1)
        self.play(FadeOut(line), FadeOut(line_label))

        # --- Ray ---
        ray = Line(start=ORIGIN, end=RIGHT*3, color=GREEN)
        ray.add_tip()  # Arrow to indicate ray direction
        ray_label = Text("Ray", font_size=28).next_to(ray, DOWN)
        self.play(Create(ray), FadeIn(ray_label))
        self.wait(1)
        self.play(FadeOut(ray), FadeOut(ray_label))

        # --- Line Segment ---
        segment = Line(start=LEFT, end=RIGHT, color=RED)
        dot1 = Dot(segment.get_start(), color=YELLOW)
        dot2 = Dot(segment.get_end(), color=YELLOW)
        segment_label = Text("Line Segment", font_size=28).next_to(segment, DOWN)
        self.play(Create(segment), FadeIn(dot1), FadeIn(dot2), FadeIn(segment_label))
        self.wait(2)
