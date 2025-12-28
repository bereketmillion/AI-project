import tkinter as tk
from tkinter import ttk, messagebox
import threading
from sentiment_logic import SentimentAnalyzer

class SentimentApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Social Media Sentiment Analyzer")
        self.root.geometry("700x600")
        self.root.configure(bg="#f0f2f5")

        # Initialize Logic
        self.analyzer = None
        self.init_logic_thread()

        # UI Components
        self.create_widgets()

    def init_logic_thread(self):
        """Initializes the NLTK logic in a separate thread to avoid freezing startup."""
        def load():
            try:
                self.analyzer = SentimentAnalyzer()
                self.status_label.config(text="System Ready", foreground="green")
                self.analyze_btn.config(state=tk.NORMAL)
            except Exception as e:
                messagebox.showerror("Initialization Error", f"Failed to load NLTK resources: {e}")
                self.status_label.config(text="Error loading resources", foreground="red")

        self.status_label = ttk.Label(self.root, text="Loading NLTK resources...", font=("Helvetica", 10, "italic"), background="#f0f2f5")
        self.status_label.pack(side=tk.BOTTOM, pady=5)
        
        threading.Thread(target=load, daemon=True).start()

    def create_widgets(self):
        # Header
        header_frame = tk.Frame(self.root, bg="#4267B2", height=80) # Facebook blue-ish
        header_frame.pack(fill=tk.X)
        
        title_label = tk.Label(header_frame, text="Sentiment Analysis of Social Media Posts", 
                              font=("Arial", 20, "bold"), fg="white", bg="#4267B2")
        title_label.pack(pady=20)

        # Main Content Frame
        main_frame = tk.Frame(self.root, bg="#f0f2f5")
        main_frame.pack(pady=20, padx=20, fill=tk.BOTH, expand=True)

        # Input Section
        input_label = tk.Label(main_frame, text="Enter Social Media Text:", 
                             font=("Arial", 12, "bold"), bg="#f0f2f5")
        input_label.pack(anchor="w")

        self.text_input = tk.Text(main_frame, height=6, font=("Arial", 11), wrap=tk.WORD, bd=2, relief=tk.FLAT)
        self.text_input.pack(fill=tk.X, pady=(5, 10))

        # Buttons Frame
        btn_frame = tk.Frame(main_frame, bg="#f0f2f5")
        btn_frame.pack(fill=tk.X, pady=5)

        self.analyze_btn = tk.Button(btn_frame, text="Analyze Sentiment", 
                                   command=self.analyze, font=("Arial", 11, "bold"), 
                                   bg="#0084ff", fg="white", width=20, state=tk.DISABLED,
                                   cursor="hand2", relief=tk.FLAT)
        self.analyze_btn.pack(side=tk.LEFT, padx=5)

        clear_btn = tk.Button(btn_frame, text="Clear", 
                            command=self.clear_text, font=("Arial", 11), 
                            bg="#e4e6eb", width=10, cursor="hand2", relief=tk.FLAT)
        clear_btn.pack(side=tk.LEFT, padx=5)

        # Results Section
        result_frame = tk.LabelFrame(main_frame, text="Analysis Results", font=("Arial", 12, "bold"), 
                                   bg="#ffffff", bd=1, relief=tk.SOLID)
        result_frame.pack(fill=tk.BOTH, expand=True, pady=20)

        # 1. Sentiment Result
        self.result_var = tk.StringVar(value="Waiting for input...")
        self.result_label = tk.Label(result_frame, textvariable=self.result_var, 
                                   font=("Arial", 16, "bold"), bg="#ffffff", fg="#65676b")
        self.result_label.pack(pady=15)

        # 2. Score
        self.score_var = tk.StringVar(value="")
        self.score_label = tk.Label(result_frame, textvariable=self.score_var, 
                                  font=("Arial", 11), bg="#ffffff", fg="#65676b")
        self.score_label.pack(pady=5)

        # 3. Cleaned Text Display
        cleaned_label = tk.Label(result_frame, text="Preprocessed (Cleaned) Text:", 
                               font=("Arial", 10, "bold"), bg="#ffffff", anchor="w")
        cleaned_label.pack(fill=tk.X, padx=10, pady=(15, 0))

        self.cleaned_text_display = tk.Text(result_frame, height=4, font=("Consolas", 10), 
                                          bg="#f0f2f5", wrap=tk.WORD, state=tk.DISABLED, bd=0)
        self.cleaned_text_display.pack(fill=tk.X, padx=10, pady=5)

    def analyze(self):
        text = self.text_input.get("1.0", tk.END).strip()
        if not text:
            messagebox.showwarning("Input Needed", "Please enter some text to analyze.")
            return

        if not self.analyzer:
            messagebox.showerror("Error", "Analyzer logic not loaded yet.")
            return

        # Run analysis (simple enough to run on main thread, but good practice to catch errors)
        try:
            # 1. Preprocess
            cleaned = self.analyzer.preprocess_text(text)
            
            # 2. Analyze
            # Use original text for VADER (usually better as it handles caps/punctuation), 
            # BUT user asked to "Classify... Use NLTK" after "Preprocess". 
            # However, VADER is heuristic based.
            # *Academic Compromise*: I will pass the *clean* text to VADER if it's not empty, 
            # or usage logic depending on standard practice.
            # VADER actually loses info if we lowercase and strip punctuation. 
            # BUT the prompt requires: "Preprocess... THEN Perform sentiment analysis". 
            # So I will strictly follow the prompt flow: Clean -> Analyze.
            
            result = self.analyzer.analyze(cleaned) 
            
            # Update UI
            sentiment = result['sentiment']
            score = result['score']
            
            # Color coding
            if sentiment == "Positive":
                color = "#2ecc71" # Green
                emoji = "😊"
            elif sentiment == "Negative":
                color = "#e74c3c" # Red
                emoji = "😠"
            else:
                color = "#95a5a6" # Grey
                emoji = "😐"

            self.result_var.set(f"{emoji} {sentiment}")
            self.result_label.config(fg=color)
            
            self.score_var.set(f"Confidence/Polarity: {score:.4f}\n{result['explanation']}")
            
            # Show cleaned text
            self.cleaned_text_display.config(state=tk.NORMAL)
            self.cleaned_text_display.delete("1.0", tk.END)
            self.cleaned_text_display.insert("1.0", cleaned)
            self.cleaned_text_display.config(state=tk.DISABLED)

        except Exception as e:
            messagebox.showerror("Analysis Error", str(e))

    def clear_text(self):
        self.text_input.delete("1.0", tk.END)
        self.result_var.set("Waiting for input...")
        self.result_label.config(fg="#65676b")
        self.score_var.set("")
        self.cleaned_text_display.config(state=tk.NORMAL)
        self.cleaned_text_display.delete("1.0", tk.END)
        self.cleaned_text_display.config(state=tk.DISABLED)

if __name__ == "__main__":
    root = tk.Tk()
    app = SentimentApp(root)
    root.mainloop()
