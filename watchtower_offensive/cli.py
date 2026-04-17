import os
import sys
import json
from .network_pentest import execute_scan
from .source_hunt import execute_hunt

def main():
    if len(sys.argv) < 2:
        print(json.dumps({"error": "Missing action. Usage: watchtower_offensive <action> <target>"}))
        sys.exit(1)

    action = sys.argv[1]
    target = sys.argv[2] if len(sys.argv) > 2 else "127.0.0.1"

    if action == "network_pentest":
        # Check if running in Docker env or explicitly requested
        use_docker = os.environ.get("WATCHTOWER_FORCE_NATIVE") != "1"
        result = execute_scan(target, use_docker=use_docker)
        print(json.dumps(result, indent=2))
        
    elif action == "source_hunt":
        result = execute_hunt(target)
        print(json.dumps(result, indent=2))

    elif action == "install":
        print(json.dumps({"status": "success", "message": "Watchtower-Offensive successfully loaded!"}))

    else:
        print(json.dumps({"error": f"Unknown action: {action}"}))
        sys.exit(1)

if __name__ == "__main__":
    main()
