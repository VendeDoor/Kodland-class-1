import random
import sounddevice as sd
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator

translator = Translator()

words_by_level = {
    "facil": ["gato", "perro", "manzana", "leche", "sol"],
    "medio": ["banano", "escuela", "amigo", "ventana", "amarillo"],
    "dificil": ["tecnologia", "universidad", "informacion", "pronunciacion", "imaginacion"]
}

print("🌟 ¡Bienvenido al juego de pronunciación bilingüe (Edición Pro)! 🎧🗣️\n")
print("📌 Instrucciones:")
print("1️⃣ Selecciona un nivel de dificultad: facil, medio o dificil.")
print("2️⃣ Traduce y pronuncia la palabra en inglés. ¡Gana más puntos si aciertas al primer intento! ⚡")
print("3️⃣ ¡Cuidado con las rachas! Acertar varias seguidas multiplica tus puntos. 🔥\n")

input("👉 Presiona Enter para comenzar...")

total_score = 0
rounds_won = 0
rounds_played = 0

while True:
    print(f"\n📊 [Puntaje actual: {total_score} pts | Rondas ganadas: {rounds_won}]")
    level = input("🎮 Seleccione el nivel de dificultad (facil, medio, dificil) o escribe 'salir': ").strip().lower()
    
    if level == "salir":
        break
        
    if level in words_by_level:
        rounds_played += 1
        print(f"\n🚀 Nivel seleccionado: {level.upper()} | Tienes 3 intentos por palabra.\n")
        word = random.choice(words_by_level[level])
        
        translated_word = translator.translate(word, src='es', dest='en').text
        
        print(f"🇪🇸 Palabra en español a traducir: ** {word.upper()} **")
        print(f"💡 Pista: La palabra en inglés tiene {len(translated_word)} letras (Empieza con '{translated_word[0].upper()}...').\n")
        
        errors = 0
        max_attempts = 3
        success = False
        attempt = 0

        while attempt < max_attempts:
            duration = 4
            sample_rate = 44100

            input(f"👉 Presiona Enter y pronuncia la palabra en inglés... (Intento {attempt + 1}/{max_attempts})")
            print("🎙️ Grabando... ¡Habla ahora!")

            recording = sd.rec(
                int(duration * sample_rate),
                samplerate=sample_rate,
                channels=1,
                dtype="int16"
            )
            sd.wait()
            wav.write("output.wav", sample_rate, recording)
            print("🔄 Grabación completa. Analizando audio...")

            recognizer = sr.Recognizer()
            try:
                with sr.AudioFile("output.wav") as source:
                    audio = recognizer.record(source)
                
                text = recognizer.recognize_google(audio, language="en")
                print(f"🗣️ Dijiste: '{text}'")
                
                if text.strip().lower() == translated_word.strip().lower():
                    print("\n🎉 ¡CORRECTO! Has pronunciado la palabra perfectamente.")
                    success = True
                    rounds_won += 1
                    
                    if attempt == 0:
                        round_points = 100
                        print("🔥 ¡Perfecto a la primera! +100 puntos (Bonus de Racha)")
                    elif attempt == 1:
                        round_points = 70
                        print("✨ ¡Bien hecho en el segundo intento! +70 puntos")
                    else:
                        round_points = 50
                        print("👍 ¡Aprobado en el último intento! +50 puntos")
                        
                    total_score += round_points
                    break
                else:
                    errors += 1
                    attempt += 1
                    print(f"❌ Pronunciación incorrecta. Te quedan {max_attempts - attempt} intentos.")
                    
            except sr.UnknownValueError:
                errors += 1
                attempt += 1
                print(f"⚠️ No se pudo entender el audio claramente. Te quedan {max_attempts - attempt} intentos.")
            except sr.RequestError as e:
                print(f"🔌 Error de conexión con el servicio: {e}")
                print("🔄 Este intento NO cuenta debido al error técnico del servidor. Inténtalo de nuevo gratis.")

        if not success:
            print(f"\n💀 ¡GAME OVER! Te has quedado sin intentos. La palabra era '{word}' (en inglés: '{translated_word}').")

        option = input("\n🔄 ¿Deseas jugar otra ronda? (si/no): ").strip().lower()
        if option != "si":
            break
    else:
        print("⚠️ Nivel no válido. Por favor, escribe exactamente: facil, medio o dificil.\n")

print("\n" + "="*40)
print("🏆 RESUMEN FINAL DE TU SESIÓN 🏆")
print("="*40)
print(f"🎮 Rondas jugadas: {rounds_played}")
print(f"🎉 Rondas ganadas: {rounds_won}")
print(f"⭐ Puntaje total acumulado: {total_score} puntos")
print("👋 ¡Gracias por usar nuestro simulador en la start-up! ¡Hasta pronto!")
print("="*40)