import json
import os
from parser_loader import load_parser
from ast_generator import generate_ast

FILE_PATH = '/home/bt/wpa_supplicant_8/wpa_supplicant/p2p_supplicant.c'
OUTPUT_PATH = 'output/p2p_supplicant.json'

# def node_to_dict(node):
#     return {
#         'type': node.type,
#         'start_point': node.start_point,
#         'end_point': node.end_point,
#         'children': [node_to_dict(child) for child in node.children]
#     }

def node_to_dict(node, source_code):
    return {
        'type': node.type,
        'text': source_code[node.start_byte:node.end_byte].decode('utf-8'),
        'start_point': node.start_point,
        'end_point': node.end_point,
        'children': [node_to_dict(child, source_code) for child in node.children]
    }



def main():
    parser = load_parser('c')
    root_node, source_code = generate_ast(parser, FILE_PATH)

    ast_dict = node_to_dict(root_node, source_code)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

    with open(OUTPUT_PATH, 'w') as f:
        json.dump(ast_dict, f, indent=2)

    print(f"✅ AST đã được lưu dưới dạng JSON tại: {OUTPUT_PATH}")

# def main():
#     parser = load_parser('c')
#     root_node = generate_ast(parser, FILE_PATH)

#     ast_dict = node_to_dict(root_node)

#     os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

#     with open(OUTPUT_PATH, 'w') as f:
#         json.dump(ast_dict, f, indent=2)

#     print(f"✅ AST đã được lưu dưới dạng JSON tại: {OUTPUT_PATH}")


# def main():
#     parser = load_parser('c')
#     root_node = generate_ast(parser, FILE_PATH)
#     print(root_node.sexp())  # In ra AST dạng S-expression

if __name__ == '__main__':
    main()
