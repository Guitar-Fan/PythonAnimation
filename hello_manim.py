from manim import *

class HelloWorld(Scene):
    def construct(self):
        text = Text("Hello, Manim!")
        self.play(Write(text))
        self.wait(1)

        equation = MathTex(r"e^{i\pi} + 1 = 0")
        self.play(Transform(text, equation))
        self.wait(1)
