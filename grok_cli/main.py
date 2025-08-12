import os
from dotenv import load_dotenv
import typer
from rich.console import Console
from openai import OpenAI

load_dotenv()

app = typer.Typer()
console = Console()

def get_api_key():
    key = os.getenv("XAI_API_KEY")
    if not key:
        console.print("[red]XAI_API_KEY not found in environment. Set it via export or .env file. Obtain from https://x.ai/api.[/red]")
        raise typer.Exit()
    return key

@app.command()
def chat():
    api_key = get_api_key()
    client = OpenAI(base_url="https://api.x.ai/v1", api_key=api_key)
    model = "grok-3"  # Default model
    messages = [{"role": "system", "content": "You are Grok, a helpful AI built by xAI."}]  # Initial system prompt
    console.print("[bold green]Welcome to Grok CLI! Type /help for commands. Default model: grok-3[/bold green]")

    while True:
        prompt = console.input("[bold blue]You: [/bold blue]")
        if prompt.startswith("/"):
            cmd = prompt[1:].split(" ")[0].lower()
            args = prompt[1 + len(cmd):].strip() if " " in prompt else ""
            if cmd == "help":
                console.print("[yellow]/model <grok-3|grok-4> - Switch model[/yellow]")
                console.print("[yellow]/clear - Clear conversation history[/yellow]")
                console.print("[yellow]/exit - Exit the chat[/yellow]")
                console.print("[yellow]/help - Show this help[/yellow]")
            elif cmd == "model":
                if args in ["grok-3", "grok-4"]:
                    model = args if args == "grok-3" else "grok-4-0709"
                    console.print(f"[green]Switched to model: {args}[/green]")
                else:
                    console.print("[red]Invalid model. Available: grok-3, grok-4[/red]")
            elif cmd == "clear":
                messages = [{"role": "system", "content": "You are Grok, a helpful AI built by xAI."}]
                console.print("[green]Conversation history cleared.[/green]")
            elif cmd == "exit":
                console.print("[green]Goodbye![/green]")
                raise typer.Exit()
            else:
                console.print("[red]Unknown command. Use /help for list.[/red]")
            continue

        messages.append({"role": "user", "content": prompt})
        console.print(f"[bold yellow]Grok ({model}): [/bold yellow]", end="")

        response_content = ""
        try:
            stream = client.chat.completions.create(
                model=model,
                messages=messages,
                stream=True
            )
            for chunk in stream:
                if chunk.choices[0].delta.content is not None:
                    content = chunk.choices[0].delta.content
                    response_content += content
                    print(content, end="", flush=True)
            print()  # Newline after response
            messages.append({"role": "assistant", "content": response_content})
        except Exception as e:
            console.print(f"[red]Error: {str(e)}. Check API key or network.[/red]")

if __name__ == "__main__":
    app()
