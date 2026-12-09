import subprocess
import os
import sys
import platform

# Windows specific colors (ANSI escape codes)
os.system('') # Enables ANSI colors in Windows terminal

class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

def clear_screen():
    os.system('cls' if platform.system() == 'Windows' else 'clear')

def print_banner():
    banner = f"""
{Colors.OKCYAN}{Colors.BOLD}========================================{Colors.ENDC}
{Colors.OKGREEN}          PyTerm v1.0.0                {Colors.ENDC}
{Colors.OKCYAN}   A Custom Terminal Emulator in Python {Colors.ENDC}
{Colors.OKCYAN}========================================{Colors.ENDC}
Type {Colors.WARNING}'help'{Colors.ENDC} for built-in commands, or any system command.
"""
    print(banner)

def main():
    clear_screen()
    print_banner()

    while True:
        # Get current working directory
        cwd = os.getcwd()
        
        # Format the prompt nicely
        prompt = f"{Colors.OKBLUE}{Colors.BOLD}[{cwd}]{Colors.ENDC} {Colors.OKGREEN}❯{Colors.ENDC} "
        
        try:
            # Get user input
            command = input(prompt).strip()
        except KeyboardInterrupt:
            # Handle Ctrl+C gracefully
            print(f"\n{Colors.WARNING}Use 'exit' to quit.{Colors.ENDC}")
            continue

        # Handle empty input
        if not command:
            continue

        # --- Built-in Commands ---
        if command.lower() in ['exit', 'quit']:
            print(f"{Colors.OKGREEN}Goodbye.{Colors.ENDC}")
            break
            
        elif command.lower() == 'clear':
            clear_screen()
            print_banner()
            continue
            
        elif command.lower() == 'help':
            print(f"\n{Colors.HEADER}Built-in Commands:{Colors.ENDC}")
            print(f"  {Colors.WARNING}clear{Colors.ENDC}  - Clear the terminal screen")
            print(f"  {Colors.WARNING}exit{Colors.ENDC}   - Close PyTerm")
            print(f"  {Colors.WARNING}help{Colors.ENDC}   - Show this menu")
            print(f"  {Colors.WARNING}sysinfo{Colors.ENDC}- Show system information")
            print(f"  {Colors.WARNING}cd{Colors.ENDC}     - Change directory (e.g., cd C:\\Users)\n")
            continue

        elif command.lower() == 'sysinfo':
            import platform
            print(f"\n{Colors.HEADER}System Information:{Colors.ENDC}")
            print(f"  OS: {platform.system()} {platform.release()}")
            print(f"  Machine: {platform.machine()}")
            print(f"  Processor: {platform.processor()}")
            print(f"  Python: {platform.python_version()}\n")
            continue

        elif command.lower().startswith('cd '):
            target_dir = command[3:].strip()
            try:
                os.chdir(target_dir)
            except FileNotFoundError:
                print(f"{Colors.FAIL}Error: Directory '{target_dir}' not found.{Colors.ENDC}")
            except Exception as e:
                print(f"{Colors.FAIL}Error: {e}{Colors.ENDC}")
            continue

        # --- System Commands ---
        try:
            # Execute the command using the OS shell
            # shell=True allows us to use built-in commands like 'dir' or 'ping'
            process = subprocess.run(
                command, 
                shell=True, 
                text=True, 
                capture_output=True # Capture output to format it
            )
            
            # Print standard output (if any)
            if process.stdout:
                print(process.stdout, end="")
                
            # Print error output in red (if any)
            if process.stderr:
                print(f"{Colors.FAIL}{process.stderr}{Colors.ENDC}", end="")

        except Exception as e:
            print(f"{Colors.FAIL}Execution Error: {e}{Colors.ENDC}")

if __name__ == "__main__":
    main()