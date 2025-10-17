import tkinter as tk
from PIL import Image, ImageTk, ImageDraw
import random

# --- COLOR PALETTE FROM IMAGE ---
DICE_FACE_COLOR = "#50207A"   # dark purple
DOT_COLOR = "#838CE5"         # blueish dots and text
BG_COLOR = "#D6B9FC"          # light lilac
TITLE_COLOR = "#838CE5"

class DiceRollerGUI:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Dice Roller")
        self.window.geometry("400x450")
        self.window.configure(bg=BG_COLOR)
        self.window.resizable(False, False)

        self.dice_base_size = 120
        self.canvas_size = 200
        self.final_result = 1
        self.is_rolling = False
        self.roll_frames = 32
        self.current_frame = 0

        self.base_images = {i: self.create_dice_image(i) for i in range(1, 7)}
        initial_image = self.pad_image_to_canvas(self.base_images[self.final_result])
        self.current_tk_image = ImageTk.PhotoImage(initial_image)

        tk.Label(
            self.window,
            text="Dice Roller",
            font=("Inter", 28, "bold"),
            fg=TITLE_COLOR,
            bg=BG_COLOR
        ).pack(pady=20)

        self.dice_label = tk.Label(
            self.window,
            image=self.current_tk_image,
            bg=BG_COLOR,
            cursor="hand2",
            width=self.canvas_size,
            height=self.canvas_size
        )
        self.dice_label.pack(pady=10)
        self.dice_label.bind("<Button-1>", self.start_roll)

        self.result_label = tk.Label(
            self.window,
            text="Click the dice to roll!",
            font=("Inter", 20, "bold"),
            fg=DICE_FACE_COLOR,
            bg=BG_COLOR
        )
        self.result_label.pack(pady=20)

    def create_dice_image(self, number, size=120):
        img = Image.new("RGBA", (size, size), color=DICE_FACE_COLOR)
        draw = ImageDraw.Draw(img)
        dot_radius = int(size * 0.12)
        offsets = [
            (0.8, 0.8),
            (0.2, 0.2),
            (0.8, 0.2),
            (0.2, 0.8),
            (0.5, 0.5),
            (0.2, 0.5),
            (0.8, 0.5),
        ]
        pips = {
            1: [4],
            2: [1, 2],
            3: [1, 4, 5],
            4: [1, 2, 3, 4],
            5: [1, 2, 3, 4, 5],
            6: [1, 2, 3, 4, 6, 7]
        }
        for pip_index in pips[number]:
            cx = int(offsets[pip_index - 1][0] * size)
            cy = int(offsets[pip_index - 1][1] * size)
            draw.ellipse(
                [cx - dot_radius, cy - dot_radius, cx + dot_radius, cy + dot_radius],
                fill=DOT_COLOR, outline=None
            )
        return img

    def pad_image_to_canvas(self, img):
        canvas = Image.new("RGBA", (self.canvas_size, self.canvas_size), color=BG_COLOR)
        x_offset = (self.canvas_size - img.width) // 2
        y_offset = (self.canvas_size - img.height) // 2
        canvas.paste(img, (x_offset, y_offset), img)
        return canvas

    def start_roll(self, event):
        if self.is_rolling:
            return
        self.is_rolling = True
        self.current_frame = 0
        self.final_result = random.randint(1, 6)
        self.result_label.config(text="Rolling...")
        self.animate_frame()

    def animate_frame(self):
        if not self.is_rolling:
            return

        if self.current_frame < self.roll_frames:
            show_face = random.randint(1, 6)
            base_img = self.base_images[show_face]
            canvas_img = self.pad_image_to_canvas(base_img)
            self.current_tk_image = ImageTk.PhotoImage(canvas_img)
            self.dice_label.config(image=self.current_tk_image)

            delay = 60
            self.current_frame += 1
            self.window.after(delay, self.animate_frame)
        else:
            final_img = self.base_images[self.final_result]
            final_canvas = self.pad_image_to_canvas(final_img)
            self.current_tk_image = ImageTk.PhotoImage(final_canvas)
            self.dice_label.config(image=self.current_tk_image)
            self.result_label.config(text=f"You rolled a {self.final_result}!")
            self.is_rolling = False

    def run(self):
        self.window.mainloop()

if __name__ == '__main__':
    try:
        DiceRollerGUI().run()
    except Exception as e:
        print(f"Error: {e}\nThis app requires Pillow: pip install Pillow")
