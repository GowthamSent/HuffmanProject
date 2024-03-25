from typing import Dict, Tuple
from huffman_node import HuffmanNode
from pri_queue import PriorityQueue

class HuffmanCoding:
    ###################### REQUIRED FUNCTIONS ##################
    # Implement these to pass the test cases
    ############################################################
    # Encodes a string and returns the huffman tree and the resulting binary sequence
    # as a string
    # NOTE ON STATIC METHODS: to call static methods, type the class name before the call, e.g. HuffmanCoding.encode(...)
    # We are using static methods because functions are self contained and don't need to maintain 
    # object state. 
    @staticmethod
    def encode(string)->Tuple[HuffmanNode, str]:
        pass
    
    # Takes the huffman tree root and the encoded string and decodes the message
    @staticmethod
    def decode(huffman_tree:HuffmanNode, encoding:str):
        pass

    ################# SUGGESTED HELPER FUNCTIONS ###################
    # The tests do not depend on these, so modify and use these however you want, or not at all
    ################################################################
    
    # Builds a priority queue from the characters in the input_string, where the priority is
    # based on how many times a character appears. Smaller counts should come off the pqueue first.
    @staticmethod
    def _generate_priority_queue(input_string:str)->PriorityQueue:
        pass

    # Builds a Huffman tree based on a priority queue using the Huffman Algorithm.
    # Dequeue 2 items at a time from the pqueue, put them under a new node, then enqueue the new node.
    # Repeat until you have only 1 node. 
    @staticmethod
    def _generate_huffman_tree(pqueue:PriorityQueue)->HuffmanNode:
        pass

    # Traverses the Huffman tree to find the binary codes for each character and returns
    # a dictionary of codes for each character
    # Tip: Don't forget to convert your 0s and 1s to strings to concatenate them!
    @staticmethod
    def _get_char_codes(huffman_tree_root:HuffmanNode)->Dict:
        pass
