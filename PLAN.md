# HELM YouTube Integration Plan

## Context

The Python YT-Search project scrapes YouTube's HTML search page and parses embedded `ytInitialData` JSON (no official API, no API key). Per requirements, this HELM integration will use the **YouTube Data API v3** instead, which means cleaner data, proper pagination, and thumbnail URLs out of the box, but requires a `YOUTUBE_API_KEY`.

---

## Architecture

### New Files

| File | Purpose |
|------|---------|
| `src/main/youtube.ts` | Main process module: YouTube Data API v3 HTTP calls |
| `src/renderer/src/panels/YouTube.tsx` | Renderer panel: search bar, results grid, trending |
| `src/renderer/src/stores/youtube.ts` | Zustand store for search state |

### Modified Files

| File | Change |
|------|--------|
| `src/shared/types.ts` | Add `YT_SEARCH` and `YT_TRENDING` to `IPC_CHANNELS`, add `HelmYTVideo` type, add `'media'` to `HelmPageId` |
| `src/preload/index.ts` | Add `ytSearch()` and `ytTrending()` bridge methods |
| `src/main/monitors/index.ts` | Register IPC handlers for YT channels |
| `src/renderer/src/App.tsx` | Add "Media" page entry between Radio and Logs, import YouTube panel |

---

## Phase 2 Build Steps

### Step 1: Types (`src/shared/types.ts`)

Add to `IPC_CHANNELS`:
```typescript
YT_SEARCH: 'yt:search',
YT_TRENDING: 'yt:trending',
```

Add types:
```typescript
export interface HelmYTVideo {
  id: string
  title: string
  channel: string
  channelId: string
  thumbnail: string        // medium quality thumbnail URL
  views: number
  viewsText: string        // formatted "2.5M views"
  published: string        // "2 weeks ago" relative text
  duration: string         // "PT4M13S" → formatted "4:13"
  url: string              // https://youtube.com/watch?v={id}
}

export interface HelmYTSearchResult {
  query: string
  videos: HelmYTVideo[]
  totalResults: number
}
```

Add `'media'` to `HelmPageId` union type.

### Step 2: Main Process Module (`src/main/youtube.ts`)

Port the core logic to TypeScript using the YouTube Data API v3:

**Search endpoint:**
```
GET https://www.googleapis.com/youtube/v3/search
  ?part=snippet&type=video&q={query}&maxResults=20&key={API_KEY}
```
Then hydrate with stats:
```
GET https://www.googleapis.com/youtube/v3/videos
  ?part=contentDetails,statistics&id={id1,id2,...}&key={API_KEY}
```

**Trending endpoint:**
```
GET https://www.googleapis.com/youtube/v3/videos
  ?part=snippet,contentDetails,statistics&chart=mostPopular
  &regionCode=US&maxResults=20&key={API_KEY}
```

Functions:
- `ytSearch(query: string, maxResults?: number): Promise<HelmYTSearchResult>`
- `ytTrending(maxResults?: number): Promise<HelmYTVideo[]>`
- `parseDuration(iso: string): string` (PT4M13S -> "4:13")
- `formatViews(count: number): string` (2500000 -> "2.5M")

API key read from `process.env.YOUTUBE_API_KEY`. If missing, return an error object so the UI can show a setup prompt.

### Step 3: IPC Layer (`src/main/monitors/index.ts` + `src/preload/index.ts`)

**monitors/index.ts** - add to `startMonitoring()`:
```typescript
ipcMain.handle(IPC_CHANNELS.YT_SEARCH, async (_e, query: string, maxResults?: number) => {
  return ytSearch(query, maxResults)
})
ipcMain.handle(IPC_CHANNELS.YT_TRENDING, async (_e, maxResults?: number) => {
  return ytTrending(maxResults)
})
```

Add cleanup in `stopMonitoring()`.

**preload/index.ts** - add to `api` object:
```typescript
ytSearch: (query: string, maxResults?: number): Promise<HelmYTSearchResult> =>
  ipcRenderer.invoke(IPC_CHANNELS.YT_SEARCH, query, maxResults),
ytTrending: (maxResults?: number): Promise<HelmYTVideo[]> =>
  ipcRenderer.invoke(IPC_CHANNELS.YT_TRENDING, maxResults),
```

### Step 4: Zustand Store (`src/renderer/src/stores/youtube.ts`)

```typescript
interface YouTubeState {
  query: string
  results: HelmYTVideo[]
  trending: HelmYTVideo[]
  loading: boolean
  error: string | null
  setQuery: (q: string) => void
  search: () => Promise<void>
  loadTrending: () => Promise<void>
}
```

### Step 5: Panel UI (`src/renderer/src/panels/YouTube.tsx`)

Layout:
```
+--------------------------------------------------+
| [Search input____________] [Search btn]          |
|                                                  |
| Results (sorted by views, descending)            |
| +------+ Title                    Views   Age    |
| |thumb | Channel                  2.5M   2w ago  |
| +------+                                        |
| +------+ Title                    Views   Age    |
| |thumb | Channel                  1.2M   3d ago  |
| +------+                                        |
| ...                                              |
+--------------------------------------------------+
```

Obsidian skin adherence:
- `bg-black` (true #000), no panel borders, no rounded corners
- Magenta `#ff3b8a` for: search button, hover states, active row highlight, view count accent
- `font-mono` (JetBrains Mono) for metadata (views, duration, age)
- `font-sans` (Inter) for titles and channel names
- Thumbnails: small (120x90), no border-radius in Obsidian
- Click row -> open in default browser via `shell.openExternal(url)`
- Empty state: show trending videos on first load
- Error state: show API key missing message with setup instructions

### Step 6: Navigation (`src/renderer/src/App.tsx`)

Add to `PAGES` array (index 9, between radio and logs):
```typescript
{
  id: 'media',
  chapter: 5,
  chapterLabel: 'V',
  label: 'Media',
  kicker: 'YouTube',
  description: 'Algorithm-free YouTube search sorted by real view counts'
}
```

Add to `PAGE_MONOGRAMS`: `media: 'MD'`
Add to `PANEL_ACCENT_HEX`: `media: '#ff3b8a'`
Add to page render switch: render `<YouTube />` panel when `currentPage === 'media'`

---

## What's NOT Included (Kept Simple)

- No playlist creation (can add later)
- No video playback in-app (just open in browser)
- No search history persistence
- No pagination (20 results per search is sufficient for v1)
- No yt-dlp dependency

---

## API Key Setup

Users set `YOUTUBE_API_KEY` as an environment variable before launching HELM. The main process reads it from `process.env`. If absent, the panel shows a clear message explaining how to get and set the key.

---

## Risk

- YouTube Data API has a default quota of 10,000 units/day. Each search costs ~100 units (search call) + ~1 unit (videos call for stats). That's ~100 searches/day. Sufficient for personal use.
- The original Python project avoids this by scraping HTML directly, but that approach is fragile (YouTube changes HTML structure) and violates ToS. The official API is the right call for a desktop app.
