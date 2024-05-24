############## YOU DO NOT NEED TO MODIFY THIS FILE #################
class HuffmanNode:
    def __init__(self, 
                 value:str, 
                 weight:int,
                 left:"HuffmanNode" =None, 
                 right: "HuffmanNode" =None) -> None:
        self.value = value
        self.weight = weight
        self.left = left
        self.right = right

    
    def __str__(self):
        return str(self.value)
