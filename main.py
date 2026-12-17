import shutil
import subprocess
import sounddevice as sd
import speech_recognition as sr
import yt_dlp


def get_brave_path() -> str | None:
  candidates = [
      shutil.which("brave"),
      r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe",
      r"C:\Program Files (x86)\BraveSoftware\Brave-Browser\Application\brave.exe",
  ]
  for path in candidates:
    if path:
      return path
  return None


def get_first_youtube_video_url(query: str) -> tuple[str, str]:
  ydl_opts = {
      "quiet": True,
      "no_warnings": True,
      "extract_flat": True,
      "skip_download": True,
  }
  with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    info = ydl.extract_info(f"ytsearch1:{query}", download=False)
    entries = info.get("entries") or []
    if not entries:
      raise RuntimeError(f"No se encontraron resultados para: {query}")

    first = entries[0]
    title = first.get("title") or "Video de YouTube"
    url = first.get("url") or first.get("webpage_url")
    if not url and first.get("id"):
      url = f"https://www.youtube.com/watch?v={first['id']}"
    if not url:
      raise RuntimeError("No se pudo obtener la URL del primer video.")
    return title, url


def play_first_youtube_in_brave(query: str) -> None:
  brave_exe = get_brave_path()
  if not brave_exe:
    raise FileNotFoundError(
        "No se encontró brave.exe. Verifica la ruta de instalación de Brave."
    )

  title, video_url = get_first_youtube_video_url(query)
  print(f"\nReproduciendo: {title}\nURL: {video_url}")

  subprocess.Popen([
      brave_exe,
      "--autoplay-policy=no-user-gesture-required",
      video_url,
  ])


def listen_for_song(seconds: float = 5.0, sample_rate: int = 16000) -> str | None:
  print(f"🎤 Habla ahora ({seconds:.0f} segundos): ¿Qué canción quieres escuchar?")
  recording = sd.rec(
      int(seconds * sample_rate),
      samplerate=sample_rate,
      channels=1,
      dtype="int16",
  )
  sd.wait()

  raw_data = recording.tobytes()
  audio_data = sr.AudioData(raw_data, sample_rate=sample_rate, sample_width=2)

  recognizer = sr.Recognizer()
  try:
    print("Procesando voz...")
    text = recognizer.recognize_google(audio_data, language="es-ES")
    print(f'Escuché: "{text}"')
    return text
  except sr.UnknownValueError:
    print("No pude entender lo que dijiste.")
    return None
  except sr.RequestError as e:
    print(f"Error al conectar con el servicio de voz: {e}")
    return None


if __name__ == "__main__":
  query = listen_for_song(seconds=5.0)
  if query:
    play_first_youtube_in_brave(query)