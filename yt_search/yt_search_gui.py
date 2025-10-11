import tkinter as tk
from tkinter import ttk
from yt_search.search import YouTubeSearcher

class YouTubeSearchGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("YT-Search")
        self.searcher = YouTubeSearcher()

        self.create_widgets()

    def create_widgets(self):
        # Search frame
        search_frame = ttk.Frame(self.root, padding="10")
        search_frame.grid(row=0, column=0, sticky="ew")

        self.search_entry = ttk.Entry(search_frame, width=50)
        self.search_entry.grid(row=0, column=0, sticky="ew")
        self.search_entry.bind("<Return>", self.perform_search)

        self.search_button = ttk.Button(search_frame, text="Search", command=self.perform_search)
        self.search_button.grid(row=0, column=1, padx=(5, 0))

        search_frame.columnconfigure(0, weight=1)

        # Results frame
        results_frame = ttk.Frame(self.root, padding="10")
        results_frame.grid(row=1, column=0, sticky="nsew")

        self.results_listbox = tk.Listbox(results_frame, height=20)
        self.results_listbox.grid(row=0, column=0, sticky="nsew")

        scrollbar = ttk.Scrollbar(results_frame, orient="vertical", command=self.results_listbox.yview)
        scrollbar.grid(row=0, column=1, sticky="ns")
        self.results_listbox.config(yscrollcommand=scrollbar.set)

        results_frame.columnconfigure(0, weight=1)
        results_frame.rowconfigure(0, weight=1)

        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(1, weight=1)

        self.results_listbox.bind("<Double-1>", self.open_selected_video)
        self.current_results = []

    def perform_search(self, event=None):
        query = self.search_entry.get()
        if not query:
            return

        self.results_listbox.delete(0, tk.END)
        self.current_results = self.searcher.search(query)

        for i, result in enumerate(self.current_results):
            self.results_listbox.insert(tk.END, f"{i+1}. {result['title']}")

    def open_selected_video(self, event=None):
        selected_indices = self.results_listbox.curselection()
        if not selected_indices:
            return

        selected_index = selected_indices[0]
        video_url = self.current_results[selected_index]['url']

        import webbrowser
        webbrowser.open(video_url)

def main():
    root = tk.Tk()
    app = YouTubeSearchGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()