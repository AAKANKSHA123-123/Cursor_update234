"""Demo script to simulate background agent watching files and running tests."""

import time
import subprocess
import os
from pathlib import Path

try:
    from watchdog.observers import Observer
    from watchdog.events import FileSystemEventHandler
    WATCHDOG_AVAILABLE = True
except ImportError:
    WATCHDOG_AVAILABLE = False
    print("⚠️  watchdog not installed. Install with: pip install watchdog")


class TestRunner(FileSystemEventHandler):
    """Runs pytest when Python files change."""
    
    def __init__(self, project_path):
        self.project_path = project_path
        self.last_run = {}
    
    def on_modified(self, event):
        if event.is_directory:
            return
        
        if event.src_path.endswith('.py'):
            # Avoid duplicate triggers
            file_path = event.src_path
            current_time = time.time()
            
            if file_path in self.last_run:
                if current_time - self.last_run[file_path] < 2:
                    return  # Skip if triggered within last 2 seconds
            
            self.last_run[file_path] = current_time
            
            print(f"\n{'='*60}")
            print(f"🔍 Background Agent: Detected change in {os.path.basename(file_path)}")
            print(f"📁 File: {file_path}")
            print(f"{'='*60}")
            print("🚀 Running pytest automatically...\n")
            
            # Change to project directory
            original_dir = os.getcwd()
            try:
                os.chdir(self.project_path)
                result = subprocess.run(
                    ["pytest", "-v", "--tb=short"],
                    capture_output=True,
                    text=True
                )
                
                # Print output
                if result.stdout:
                    print(result.stdout)
                if result.stderr:
                    print(result.stderr)
                
                if result.returncode == 0:
                    print("✅ Tests passed!")
                else:
                    print("❌ Some tests failed")
                    
            except Exception as e:
                print(f"⚠️  Error running tests: {e}")
            finally:
                os.chdir(original_dir)
            
            print(f"\n{'='*60}")
            print("👀 Background Agent continues watching...")
            print(f"{'='*60}\n")


def find_api_projects():
    """Find available API projects to watch."""
    current_dir = Path(".")
    api_projects = []
    
    for item in current_dir.iterdir():
        if item.is_dir() and item.name.endswith("_api"):
            api_projects.append(item.name)
    
    return api_projects


def main():
    """Main function to run background agent demo."""
    print("\n" + "="*60)
    print("🤖 BACKGROUND AGENT DEMO")
    print("="*60)
    
    if not WATCHDOG_AVAILABLE:
        print("\n❌ Please install watchdog first:")
        print("   pip install watchdog")
        return
    
    # Find API projects
    api_projects = find_api_projects()
    
    if not api_projects:
        print("\n⚠️  No API projects found. Watching current directory...")
        watch_path = "."
        project_path = "."
    else:
        print(f"\n📦 Found API projects: {', '.join(api_projects)}")
        print("\nSelect project to watch:")
        for i, project in enumerate(api_projects, 1):
            print(f"  {i}. {project}")
        
        try:
            choice = input("\nEnter number (or press Enter for first project): ").strip()
            if choice:
                selected = api_projects[int(choice) - 1]
            else:
                selected = api_projects[0]
            
            watch_path = selected
            project_path = selected
            print(f"\n✅ Watching: {selected}")
        except (ValueError, IndexError):
            print("\n⚠️  Invalid choice. Using first project...")
            watch_path = api_projects[0]
            project_path = api_projects[0]
    
    print(f"\n👀 Background Agent is now watching Python files in: {watch_path}")
    print("   Make a change to any .py file to trigger tests automatically!")
    print("   Press Ctrl+C to stop watching\n")
    print("="*60 + "\n")
    
    # Set up file watcher
    event_handler = TestRunner(project_path)
    observer = Observer()
    observer.schedule(event_handler, path=watch_path, recursive=True)
    observer.start()
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n\n🛑 Stopping background agent...")
        observer.stop()
        print("✅ Background agent stopped.\n")
    
    observer.join()


if __name__ == "__main__":
    main()
