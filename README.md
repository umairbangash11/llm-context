# LLM Context

A Python project that demonstrates how to use context-aware LLM agents with the OpenAI Agents framework and Google's Gemini model.

## Overview

This project showcases how to create a personalized AI assistant that can access and use contextual information about users. It uses the `openai-agents` library with Google's Gemini 2.5 Flash model to create a dynamic, context-aware conversational agent.

## Features

- **Context-Aware Conversations**: The agent can access user information like name and age
- **Dynamic Instructions**: Instructions are generated based on the current context
- **Gemini Integration**: Uses Google's Gemini 2.5 Flash model via OpenAI-compatible API
- **Async Support**: Built with asyncio for efficient concurrent operations
- **Type Safety**: Uses Pydantic models for structured data validation

## Prerequisites

- Python 3.12 or higher
- Google Gemini API key

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd llm-context
```

2. Install dependencies using uv (recommended) or pip:
```bash
# Using uv
uv sync

# Or using pip
pip install -r requirements.txt
```

3. Set up your environment variables:
```bash
# Create a .env file
echo "GEMINI_API_KEY=your_gemini_api_key_here" > .env
```

## Configuration

### Environment Variables

- `GEMINI_API_KEY`: Your Google Gemini API key (required)

### Getting a Gemini API Key

1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Create a new API key
3. Add it to your `.env` file

## Usage

### Basic Usage

Run the main script to see the agent in action:

```bash
python main.py
```

This will:
1. Initialize a Gemini model client
2. Create a context with user information
3. Run the agent with a sample query
4. Display the response

### Customizing Context

You can modify the `MyContext` class to include additional user information:

```python
class MyContext(BaseModel):
    user_name: str
    age: int
    location: str
    preferences: List[str]
```

### Customizing Instructions

Modify the `dynamic_instructions` function to change how the agent behaves:

```python
def dynamic_instructions(ctx: RunContextWrapper[MyContext], agent) -> str:
    return f"You are a personal assistant for {ctx.context.user_name}, who is {ctx.context.age} years old. Be friendly and helpful."
```

## Project Structure

```
llm-context/
├── main.py          # Main application file
├── pyproject.toml   # Project configuration and dependencies
├── README.md        # This file
└── uv.lock         # Dependency lock file
```

## Dependencies

- `openai-agents>=0.2.4`: Core agent framework
- `python-dotenv`: Environment variable management
- `pydantic`: Data validation and settings management

## Example Output

When you run the application, you should see output similar to:

```
The user's name is Ali and the age is 12.
```

## Development

### Adding New Features

1. **New Context Fields**: Add fields to the `MyContext` class
2. **Custom Tools**: Use the `@function_tool` decorator to add custom functions
3. **Different Models**: Modify the model configuration in `main.py`

### Running Tests

```bash
# Add tests to your project and run them
python -m pytest
```

## Troubleshooting

### Common Issues

1. **API Key Not Found**: Ensure your `.env` file contains the `GEMINI_API_KEY`
2. **Import Errors**: Make sure all dependencies are installed with `uv sync`
3. **Model Errors**: Verify your API key has access to Gemini 2.5 Flash

### Debug Mode

Enable verbose logging by uncommenting the logging line in `main.py`:

```python
enable_verbose_stdout_logging()
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- [OpenAI Agents](https://github.com/openai/agents) for the agent framework
- [Google Gemini](https://ai.google.dev/) for the LLM model
- [Pydantic](https://pydantic.dev/) for data validation
