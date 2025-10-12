"""
YouTube search functionality
"""

import json
import urllib.request
import urllib.parse
import re
from typing import List, Dict

class YouTubeMusicSearcher:
    """Handle YouTube Music searches without the algorithm"""

    def __init__(self):
        self.base_url = "https://music.youtube.com"

    def search(self, query: str, max_results: int = 20) -> List[Dict]:
        """
        Search YouTube Music and return track data
        """
        query_encoded = urllib.parse.quote(query)
        search_url = f"{self.base_url}/search?q={query_encoded}"

        try:
            req = urllib.request.Request(
                search_url,
                headers={
                    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
                    'Accept-Language': 'en-US,en;q=0.9'
                }
            )

            with urllib.request.urlopen(req) as response:
                html = response.read().decode('utf-8')

            # Extract initial data
            pattern = r'var ytInitialData = ({.*?});'
            match = re.search(pattern, html)

            if not match:
                return []

            data = json.loads(match.group(1))
            videos = []

            try:
                contents = data['contents']['twoColumnSearchResultsRenderer']['primaryContents']['sectionListRenderer']['contents']

                for content in contents:
                    if 'itemSectionRenderer' not in content:
                        continue

                    for item in content['itemSectionRenderer']['contents']:
                        if 'musicResponsiveListItemRenderer' not in item:
                            continue

                        track = item['musicResponsiveListItemRenderer']
                        track_data = self._parse_track(track)
                        if track_data:
                            videos.append(track_data)

                        if len(videos) >= max_results:
                            return videos

            except KeyError:
                pass

            return videos

        except Exception:
            return []

    def _parse_track(self, track: Dict) -> Dict:
        """Parse track data from YouTube Music response"""
        try:
            video_id = track['playlistItemData']['videoId']

            title = track['flexColumns'][0]['musicResponsiveListItemFlexColumnRenderer']['text']['runs'][0]['text']

            flex_columns = track['flexColumns']

            # Extract artists, album, duration
            artists = []
            album = None
            duration = None

            # The second column contains various bits of info
            if len(flex_columns) > 1:
                runs = flex_columns[1]['musicResponsiveListItemFlexColumnRenderer']['text']['runs']
                for i, run in enumerate(runs):
                    if run.get('navigationEndpoint'): # Artist or album
                        if 'browseEndpoint' in run['navigationEndpoint']:
                            if 'MUSIC_PAGE_TYPE_ARTIST' in run['navigationEndpoint']['browseEndpoint']['browseId']:
                                artists.append(run['text'])
                            elif 'MUSIC_PAGE_TYPE_ALBUM' in run['navigationEndpoint']['browseEndpoint']['browseId']:
                                album = run['text']
                    elif re.match(r'\d{1,2}:\d{2}', run['text']):
                        duration = run['text']

            return {
                'id': video_id,
                'title': title,
                'artists': ", ".join(artists),
                'album': album,
                'duration': duration,
                'views': 0, # Not available in this format
                'views_text': 'N/A',
                'channel': artists[0] if artists else 'Unknown',
                'channel_verified': False, # Not available
                'age': 'N/A',
                'url': f"youtu.be/{video_id}",
                'full_url': f"https://music.youtube.com/watch?v={video_id}"
            }
        except (KeyError, IndexError):
            return None
