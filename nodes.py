class MinimalNode:
    def __init__(self):
        pass

    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "any_input": ("*",),
            },
        }

    RETURN_TYPES = ("*",)
    FUNCTION = "do_nothing"

    CATEGORY = "Example"

    def do_nothing(self, any_input):
        return (any_input,)


NODE_CLASS_MAPPINGS = {
    "MinimalNode": MinimalNode
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "MinimalNode": "Minimal Node"
}
