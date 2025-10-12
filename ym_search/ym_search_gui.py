import tkinter as tk
from tkinter import ttk
from .search import YouTubeMusicSearcher
from .utils import create_playlist_url
import webbrowser

class YouTubeMusicSearchGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("YM-Search")
        self.searcher = YouTubeMusicSearcher()
        self.current_results = []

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

        columns = ("#", "Title", "Channel", "Views", "Age", "Duration")
        self.tree = ttk.Treeview(results_frame, columns=columns, show="headings")
        self.tree.grid(row=0, column=0, sticky="nsew")

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100)

        self.tree.column("#", width=30, anchor='center')
        self.tree.column("Title", width=400)
        self.tree.column("Channel", width=150)
        self.tree.column("Views", width=100, anchor='center')
        self.tree.column("Age", width=100, anchor='center')
        self.tree.column("Duration", width=100, anchor='center')


        scrollbar = ttk.Scrollbar(results_frame, orient="vertical", command=self.tree.yview)
        scrollbar.grid(row=0, column=1, sticky="ns")
        self.tree.config(yscrollcommand=scrollbar.set)

        results_frame.columnconfigure(0, weight=1)
        results_frame.rowconfigure(0, weight=1)

        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(1, weight=1)

        instruction_label = ttk.Label(self.root, text="Double-click a track to open it.", padding="10")
        instruction_label.grid(row=2, column=0, sticky="w")

        self.playlist_button = ttk.Button(self.root, text="Create Playlist from Results", command=self.create_playlist)
        self.playlist_button.grid(row=2, column=0, sticky="e", padx=10, pady=10)

        self.tree.bind("<Double-1>", self.open_selected_track)

    def perform_search(self, event=None):
        query = self.search_entry.get()
        if not query:
            return

        for i in self.tree.get_children():
            self.tree.delete(i)

        self.current_results = self.searcher.search(query)

        for i, result in enumerate(self.current_results, 1):
            channel = result.get('channel', 'N/A')
            if result.get('channel_verified'):
                channel += ' ✓'

            self.tree.insert("", "end", iid=result['id'], values=(
                i,
                result.get('title', 'N/A'),
                channel,
                result.get('views_text', 'N/A'),
                result.get('age', 'N/A'),
                result.get('duration', 'N/A')
            ))

    def open_selected_track(self, event=None):
        selected_item = self.tree.selection()
        if not selected_item:
            return

        track_id = selected_item[0]
        track_url = f"https://music.youtube.com/watch?v={track_id}"
        webbrowser.open(track_url)

    def create_playlist(self):
        if not self.current_results:
            return

        video_ids = [result['id'] for result in self.current_results]
        playlist_url = create_playlist_url(video_ids)

        if playlist_url:
            webbrowser.open(playlist_url)

def main():
    root = tk.Tk()
    app = YouTubeMusicSearchGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()