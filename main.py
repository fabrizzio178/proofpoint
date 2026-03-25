import os
import sys

current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.append(current_dir)

from infrastructure.csv_repository import CsvRepository
from infrastructure.markdown_repository import MarkdownRepository
from infrastructure.text_repository import TextRepository
from application.episode_use_case import CleanEpisodesUseCase
from application.word_frequency_use_case import WordFrequencyUseCase

def main():
    print("Iniciando The Streaming Service's Challenge...")

    input_episodes = os.path.join(current_dir, "data", "input", "episodes.csv")
    output_episodes = os.path.join(current_dir, "data", "output", "episodes_clean.csv")
    output_report = os.path.join(current_dir, "data", "output", "report.md")
    input_text = os.path.join(current_dir, "data", "input", "text_sample.txt")

    os.makedirs(os.path.dirname(output_episodes), exist_ok=True)

    print("\n--- Ejercicio B: Lost Episodes ---")
    if not os.path.exists(input_episodes):
        print(f"Error: {input_episodes} no fue encontrado.")
    else:
        csv_repo = CsvRepository(input_episodes, output_episodes)
        report_repo = MarkdownRepository(output_report)
        
        episode_uc = CleanEpisodesUseCase(csv_repo, report_repo)
        episode_uc.execute()
        
        print("Carga, limpieza y exportación exitosa.")
        print(f"Archivos generados: \n- {output_episodes}\n- {output_report}")

    if not os.path.exists(input_text):
        print(f"Error: {input_text} no fue encontrado.")
    else:
        text_repo = TextRepository(input_text)
        word_uc = WordFrequencyUseCase(text_repo)
        word_uc.execute()

    print("Finalizado.")

if __name__ == "__main__":
    main()
