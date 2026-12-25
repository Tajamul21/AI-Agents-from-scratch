"""Check that your laptop is ready for EN.601.213 AI Agents from Scratch.

Run it in a terminal, from the folder that contains this file:

    python check_setup.py                 checks the course model, qwen3.5:4b
    python check_setup.py llama3.2:3b     checks another model

It runs five checks in order and stops at the first one that fails, with the fix.
"""
import importlib.util
import inspect
import sys
import urllib.request

MODEL = sys.argv[1] if len(sys.argv) > 1 else "qwen3.5:4b"
SETUP_GUIDE = "https://tajamul21.github.io/AI-Agents-from-scratch/setup.html"


def ok(text):
    print("  [ok]  ", text)


def stop(problem, fix):
    print("  [stop]", problem)
    print()
    print("  How to fix it:")
    for line in fix:
        print("    " + line)
    print()
    print("  Then run this script again. Full instructions:", SETUP_GUIDE)
    sys.exit(1)


def main():
    print("Checking your setup for AI Agents from Scratch (model: %s)" % MODEL)
    print()

    # 1. Python
    version = "%d.%d.%d" % sys.version_info[:3]
    if sys.version_info < (3, 9):
        stop("Python %s is too old. The course needs Python 3.9 or newer." % version,
             ["Install a current Python from https://www.python.org/downloads/ and use it to run this script."])
    ok("Python %s" % version)

    # 2. The ollama Python package
    try:
        import ollama
    except ImportError:
        stop("The Python package `ollama` is not installed for this Python (%s)." % sys.executable,
             ["%s -m pip install -U ollama" % sys.executable])
    if "think" not in inspect.signature(ollama.chat).parameters:
        stop("Your `ollama` Python package is out of date.",
             ["%s -m pip install -U ollama" % sys.executable])
    ok("the `ollama` Python package is installed")

    # 3. The Ollama server
    try:
        with urllib.request.urlopen("http://localhost:11434", timeout=3) as page:
            page.read()
    except OSError:
        stop("The Ollama server is not answering at http://localhost:11434.",
             ["macOS and Windows: open the Ollama app. Its icon appears in the menu bar or the system tray.",
              "Linux: run `ollama serve` in a second terminal and leave it running.",
              "Not installed yet? Download it from https://ollama.com/download"])
    ok("the Ollama server is running")

    # 4. The model
    installed = [m.model for m in ollama.list().models]
    if MODEL not in installed and MODEL + ":latest" not in installed:
        stop("The model %s has not been downloaded. Models you have: %s" % (MODEL, ", ".join(installed) or "none"),
             ["ollama pull %s" % MODEL])
    ok("the model %s is downloaded" % MODEL)

    # 5. One real call
    print("  ...asking the model one question (the first call loads the model, so it can take a minute)")
    messages = [{"role": "user", "content": "Reply with exactly one word: ready"}]
    options = {"temperature": 0, "num_predict": 20}
    try:
        try:
            reply = ollama.chat(model=MODEL, messages=messages, think=False, options=options)
        except ollama.ResponseError as err:
            if "does not support thinking" not in str(err):
                raise
            reply = ollama.chat(model=MODEL, messages=messages, options=options)
    except Exception as err:
        stop("The model did not answer: %s" % err,
             ["Close other programs to free memory, then try again.",
              "If it still fails, try the smaller model:  ollama pull llama3.2:3b   then   python check_setup.py llama3.2:3b",
              "If that fails too, use Google Colab (see the setup guide) and come to the optional lab on Thursday."])
    ok("the model answered: %r" % reply.message.content.strip())

    speed = None
    if reply.eval_count and reply.eval_duration:
        speed = reply.eval_count / (reply.eval_duration / 1e9)
        print("         speed: about %.0f tokens per second" % speed)

    # Extras: not required, but good to know
    print()
    if importlib.util.find_spec("notebook") or importlib.util.find_spec("jupyterlab"):
        ok("Jupyter is installed, so you can open the lab notebooks")
    else:
        print("  [note] Jupyter was not found for this Python. To open the lab notebooks, either run")
        print("           %s -m pip install notebook" % sys.executable)
        print("         or open them in VS Code with the Python and Jupyter extensions.")
    if speed is not None and speed < 5:
        print("  [note] That speed is on the slow side. The labs will work, but consider the smaller model")
        print("         (ollama pull llama3.2:3b) or Google Colab. The setup guide explains both.")

    print()
    print("All five checks passed. You are ready for Meeting 1.")


if __name__ == "__main__":
    main()
