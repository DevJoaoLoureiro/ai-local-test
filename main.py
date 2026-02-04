import subprocess
import time

MODEL_NAME = "qwen2.5:7b"

def run_prompt(prompt: str):
    start = time.time()

    result = subprocess.run(
        ["ollama", "run", MODEL_NAME, prompt],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )

    end = time.time()

    return result.stdout.strip(), round(end - start, 2)


if __name__ == "__main__":
    print(f"Modelo: {MODEL_NAME})")
    print("Escreve 'sair' caso queira sair.\n")

    while True:
        try:
            prompt = input("Voce > ")

            if prompt.lower() in ["sair", "Sair"]:
                print("Volte sempre")
                break

            output, elapsed = run_prompt(prompt)

            print("Modelo >")
            print(output)
            print(f"\n[tempo de resposta: {elapsed}s]\n")

        except KeyboardInterrupt:
            print("\n A sair...")
            break
