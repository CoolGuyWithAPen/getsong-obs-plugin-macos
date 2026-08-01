import subprocess
import obspython as obs

song_box = ""
artist_box = ""
previous_text = ""

def script_description():
    return "This will update a text box to a now playing\nMade by CoolGuyWithAPen"

def script_properties():
    props = obs.obs_properties_create()
    obs.obs_properties_add_text(props, "song_box", "Text Box ID for song name", obs.OBS_TEXT_DEFAULT)
    obs.obs_properties_add_text(props, "artist_box", "Text Box ID for artist name", obs.OBS_TEXT_DEFAULT)
    return props

def script_defaults(settings):
    obs.obs_data_set_default_string(settings, "song_box", "box-1")
    obs.obs_data_set_default_string(settings, "artist_box", "box-2")

def script_update(settings):
    global song_box
    global artist_box
    song_box = obs.obs_data_get_string(settings, "song_box")
    artist_box = obs.obs_data_get_string(settings, "artist_box")

def script_load(settings):
    obs.timer_add(update_now_playing, 1000)

def script_unload():
    obs.timer_remove(update_now_playing)

def get_song_name():
    try:
        name = subprocess.check_output(['/opt/homebrew/bin/nowplaying-cli', 'get', 'title'], text=True).strip()
        return name
    except:
        return "none"

def get_song_artist():
    try:
        artist = subprocess.check_output(['/opt/homebrew/bin/nowplaying-cli', 'get', 'artist'], text=True).strip()
        return artist
    except:
        return "none"

def set_song_source(source_name, new_text):
    source = obs.obs_get_source_by_name(source_name)
    if source is None:
        return
    settings = obs.obs_data_create()
    obs.obs_data_set_string(settings, "text", new_text)
    obs.obs_source_update(source, settings)
    obs.obs_data_release(settings)
    obs.obs_source_release(source)

def set_artist_source(source_name, new_text):
    source = obs.obs_get_source_by_name(source_name)
    if source is None:
        return
    settings = obs.obs_data_create()
    obs.obs_data_set_string(settings, "text", new_text)
    obs.obs_source_update(source, settings)
    obs.obs_data_release(settings)
    obs.obs_source_release(source)

def update_now_playing():
    global previous_text
    global song_box
    global artist_box
    songname = get_song_name()
    songartist = get_song_artist()
    if songname != "none" and songartist != "none":
        text = f"Playing {songname}, by {songartist}"
    else:
        text = "Nothing's playing"
    if previous_text != text:
        print(text)
        previous_text = text
        set_song_source(song_box, songname)
        set_artist_source(artist_box, songartist)