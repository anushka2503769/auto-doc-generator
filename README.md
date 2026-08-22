# Auto-Doc Generator 

An AI-powered developer tool that scans Python source files, interprets code logic using Abstract Syntax Trees (AST), and automatically generates clean, professional documentation and `README.md` outlines.

## Project Summary

Documentation debt is one of the most common bottlenecks in software development. Writing and maintaining API references, class breakdowns, and project outlines manually takes valuable time away from building features. 

**Auto-Doc Generator** bridges the gap between raw source code and developer documentation by:
* **Parsing AST:** Safely inspecting Python code structure (functions, arguments, classes, and methods) without executing the code.
* **Leveraging AI:** Using LLMs to synthesize human-readable descriptions, technical overviews, and structured Markdown output.
* **Streamlining Workflows:** Providing a fast, command-line interface (CLI) to output ready-to-use documentation files in seconds.

---

## Features

* **AST-Powered Inspection:** Automatically extracts functions, classes, and existing docstrings.
* **AI-Enhanced Summaries:** Generates clear project overviews and API references using OpenAI.
* **Fallback Mock Mode:** Functions out-of-the-box even without an API key for quick structural templates.
* **Rich CLI Feedback:** Beautiful terminal output powered by `Click` and `Rich`.

---

## Installation

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/your-username/auto-doc-generator.git](https://github.com/your-username/auto-doc-generator.git)
   cd auto-doc-generator


2. **Install dependencies and package locally:**
```bash
pip install -r requirements.txt
pip install -e .

```


3. **Configure your environment variables:**
Create a `.env` file in the root directory and add your OpenAI API key:
```bash
cp .env.example .env

```


Open `.env` and fill in your key:
```env
OPENAI_OPENAI_API_KEY=your_openai_api_key_here

```



---

## How to Use It

Once installed, you can use the `autodoc` command directly from your terminal against any target Python source file.

### Basic Usage

Scan a script and output a generated documentation file:

```bash
autodoc path/to/your_script.py

```

### Custom Output Path

Specify a custom destination for your generated documentation:

```bash
autodoc path/to/your_script.py -o API_REFERENCE.md

```

---

## Project Structure

```text
auto-doc-generator/
├── autodoc/
│   ├── __init__.py
│   ├── cli.py        # Command-line interface logic
│   ├── generator.py  # AI integration & prompt engineering
│   └── parser.py     # Python AST code parser
├── .env.example
├── .gitignore
├── pyproject.toml
├── requirements.txt
└── README.md

```

## License

Distributed under the MIT License. See `LICENSE` for more information.

```

```
