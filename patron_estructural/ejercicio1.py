# ADAPTER
class ReproductorViejo:
    """Esta es la clase existente que no queremos modificar (Legacy)"""

    def reproducir_wav(self, archivo):
        print(f"[Sistema Viejo] Reproduciendo archivo de audio: {archivo}")


class AdaptadorMP3:
    """Esta clase adapta la interfaz nueva a la vieja"""

    def __init__(self, reproductor_viejo):
        self.reproductor_viejo = reproductor_viejo

    def reproducir(self, archivo_mp3):
        print(f"Petición para: {archivo_mp3}")

        # Simulación de conversión
        print("Convirtiendo formato MP3 a WAV...")
        archivo_convertido = archivo_mp3.replace(".mp3", ".wav")

        print("Enviando archivo convertido al sistema antiguo...")
        self.reproductor_viejo.reproducir_wav(archivo_convertido)


equipo_antiguo = ReproductorViejo()


adaptador = AdaptadorMP3(equipo_antiguo)

adaptador.reproducir("mi_musica_moderna.mp3")
