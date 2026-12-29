# Architecture

Matrix AI turns a user question and a small set of text files into one comparison table.

```mermaid
flowchart LR
  files[Text files] --> validate[Validate documents]
  query[User query] --> prompt[Build prompt]
  validate --> prompt
  prompt --> groq[Groq LLM]
  groq --> parse[Parse CSV markers]
  parse --> matrix[Comparison matrix]
```

## Pipeline

1. **Documents**  
   `matrix_ai.documents` loads `.txt` files, checks UTF-8, size, emptiness, and duplicate names.

2. **Prompt**  
   `matrix_ai.prompts` asks the model for a CSV with `Item` first and `What is missing?` last.

3. **Model**  
   `matrix_ai.llm` calls Groq with `GROQ_API_KEY`. The default model is Llama 4 Scout.

4. **Parser**  
   `matrix_ai.parser` extracts the CSV between `---` markers and builds a pandas DataFrame.

5. **Surfaces**  
   The same pipeline powers the Streamlit app and the `matrix-ai` CLI.

## Limits

- 1 to 5 text files
- UTF-8 `.txt` only
- Each file must stay under 200,000 characters
- A Groq API key is required for live analysis
