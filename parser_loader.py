from tree_sitter import Language, Parser

def load_parser(lang_name='c'):
    lang_path = 'build/my-languages.so'
    language = Language(lang_path, lang_name)
    parser = Parser()
    parser.set_language(language)
    return parser
