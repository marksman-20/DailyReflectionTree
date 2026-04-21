import json
import sys
import os

def evaluate_condition(cond, state):
    if cond == "default":
        return True
    
    # simple parser: var1 > var2 or var1 == value
    tokens = cond.split(" ")
    if len(tokens) == 3:
        left, op, right = tokens
        
        val_left = state.get(left, 0)
        
        # Determine val_right
        if right.isdigit():
            val_right = int(right)
        elif right in state:
            val_right = state[right]
        else:
            val_right = right
            
        if op == ">":
            return val_left > val_right
        elif op == ">=":
            return val_left >= val_right
        elif op == "<":
            return val_left < val_right
        elif op == "<=":
            return val_left <= val_right
        elif op == "==":
            return str(val_left) == str(val_right)
        elif op == "!=":
            return str(val_left) != str(val_right)
            
    return False

def interpolate_text(text, state, answers):
    import re
    # matches {node_id.answer} or {state.var}
    def replacer(match):
        path = match.group(1)
        if path.startswith("state."):
            var = path.split(".")[1]
            return str(state.get(var, ""))
        else:
            parts = path.split(".")
            if len(parts) == 2 and parts[1] == "answer":
                return str(answers.get(parts[0], ""))
            # Support variables directly
            return str(state.get(path, ""))

    return re.sub(r'\{([^}]+)\}', replacer, text)

def compute_dominance(state):
    # Pre-compute dominant strings for summary
    if state.get("axis1_internal", 0) > state.get("axis1_external", 0):
        state["axis1_dominant"] = "an internal"
    else:
        state["axis1_dominant"] = "an external"
        
    if state.get("axis2_contribution", 0) > state.get("axis2_entitlement", 0):
        state["axis2_dominant"] = "contribution"
    else:
        state["axis2_dominant"] = "entitlement"
        
    if state.get("axis3_altrocentric", 0) > state.get("axis3_selfcentric", 0):
        state["axis3_dominant"] = "an altrocentric"
    else:
        state["axis3_dominant"] = "a self-centric"

def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <tree.json>")
        sys.exit(1)
        
    with open(sys.argv[1], 'r') as f:
        tree = json.load(f)
        
    nodes = {n['id']: n for n in tree['nodes']}
    
    # Initialize state
    state = {
        "axis1_internal": 0,
        "axis1_external": 0,
        "axis2_contribution": 0,
        "axis2_entitlement": 0,
        "axis3_altrocentric": 0,
        "axis3_selfcentric": 0
    }
    answers = {}
    
    current_node_id = tree.get("start_node", "n1_start")
    
    print("\n--- Daily Reflection Session ---")
    
    while current_node_id:
        node = nodes[current_node_id]
        node_type = node.get("type")
        
        # compute dominances prior to interpolation
        compute_dominance(state)
        
        if "text" in node:
            text = interpolate_text(node["text"], state, answers)
        else:
            text = ""
            
        if node_type == "start":
            print(f"\n{text}")
            current_node_id = node.get("target")
            
        elif node_type == "reflection" or node_type == "bridge":
            print(f"\n[Reflection] {text}")
            input("\n(Press Enter to continue...)")
            current_node_id = node.get("target")
            
        elif node_type == "summary":
            print(f"\n[Summary] {text}")
            current_node_id = node.get("target")
            
        elif node_type == "question":
            print(f"\n{text}")
            options = node.get("options", [])
            for i, opt in enumerate(options):
                print(f"  {i+1}) {opt['text']}")
                
            choice = -1
            while True:
                try:
                    choice_str = input(f"Choose (1-{len(options)}): ")
                    choice = int(choice_str) - 1
                    if 0 <= choice < len(options):
                        break
                    print("Invalid choice, try again.")
                except ValueError:
                    print("Please enter a number.")
                    
            selected_opt = options[choice]
            answers[current_node_id] = selected_opt['text']
            
            # Apply signal if any
            signal = selected_opt.get("signal")
            if signal:
                state[signal] = state.get(signal, 0) + 1
                
            current_node_id = selected_opt.get("target", node.get("target"))
            
        elif node_type == "decision":
            rules = node.get("rules", [])
            matched = False
            for rule in rules:
                if evaluate_condition(rule["condition"], state):
                    current_node_id = rule["target"]
                    matched = True
                    break
            if not matched:
                current_node_id = node.get("target")
                
        elif node_type == "end":
            if text:
                print(f"\n{text}")
            print("\n--- Session End ---\n")
            break
            
        else:
            print(f"Unknown node type: {node_type}")
            break

if __name__ == "__main__":
    main()
