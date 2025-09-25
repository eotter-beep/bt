import customtkinter as ctk
import subprocess
import os

# Initialize the app
ctk.set_appearance_mode("System")
ctk.set_default_color_theme("dark-blue")

class TerminalApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("BeautifulTerminal")
        self.geometry("600x400")
        
        # Fullscreen state
        self.is_fullscreen = False
        
        # Font configuration
        self.setup_fonts()
        
        # Output text box
        self.output_box = ctk.CTkTextbox(self, height=300, font=self.text_font)
        self.output_box.pack(pady=10, padx=10, fill="both", expand=True)
        self.output_box.configure(state="disabled")
        
        # Input entry
        self.input_entry = ctk.CTkEntry(self, placeholder_text="Enter command...", font=self.entry_font)
        self.input_entry.pack(pady=5, padx=10, fill="x")
        self.input_entry.bind("<Return>", self.run_command)
        
        # Fullscreen button
        self.fullscreen_button = ctk.CTkButton(self, text="Toggle Fullscreen", command=self.toggle_fullscreen, font=self.button_font)
        self.fullscreen_button.pack(pady=5)
    
    def setup_fonts(self):
        """Setup custom fonts from TTF files"""
        try:
            # Method 1: Specify the full path to your TTF file
            ttf_path = "JetBrainsMono-Medium.ttf"  # Change this to your actual TTF file path
            
            # Create fonts with different sizes
            self.text_font = ctk.CTkFont(family=available_font, size=12)
            self.entry_font = ctk.CTkFont(family=available_font, size=12)
            self.button_font = ctk.CTkFont(family=available_font, size=12)
            
        except Exception as e:
            print(f"Font setup error: {e}")
            # Fallback to default fonts
            self.text_font = None
            self.entry_font = None
            self.button_font = None
    
    def run_command(self, event=None):
        command = self.input_entry.get()
        self.input_entry.delete(0, "end")
        self.execute_command(command)
    
    def execute_command(self, command):
        """Run the command and display output."""
        self.output_box.configure(state="normal")
        self.output_box.insert("end", f"> {command}\n")
        
        try:
            result = subprocess.run(command, shell=True, capture_output=True, text=True)
            if result.stdout:
                self.output_box.insert("end", result.stdout)
            if result.stderr:
                self.output_box.insert("end", result.stderr)
        except Exception as e:
            self.output_box.insert("end", f"Error: {e}\n")
        
        self.output_box.configure(state="disabled")
        self.output_box.see("end")
    
    def toggle_fullscreen(self):
        self.is_fullscreen = not self.is_fullscreen
        self.attributes("-fullscreen", self.is_fullscreen)

if __name__ == "__main__":
    app = TerminalApp()
    app.mainloop()
