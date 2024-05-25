from typing import Dict, Tuple
from huffman_node import HuffmanNode
from pri_queue import PriorityQueue, PriorityQueueItem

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
        print()
        # string=HuffmanCoding._format_string(string)
        answer_node=HuffmanCoding._generate_huffman_tree(HuffmanCoding._generate_priority_queue(string))
        codes=HuffmanCoding._get_char_codes(answer_node)
        answer_code=""
        for char in string:
            answer_code+=codes[char]
        
        print("encoding: ")
        print(f"to be encoded- {string}")
        print("secret code: "+answer_code)
        # print(HuffmanCoding._get_letter_freq(string))
        print()
        return(answer_node, answer_code)
    
    @staticmethod
    def get_key_of_val(value, diction, word)->str:
        for k in diction.keys():
            if diction[k]==value:
                return k

    
    # Takes the huffman tree root and the encoded string and decodes the message
    @staticmethod
    def decode(huffman_tree:HuffmanNode, encoding:str):
        print()
        encode_original = encoding
        code_dict=HuffmanCoding._get_char_codes(huffman_tree)
        print("decoding: ")
        print(code_dict)
        print()
        answer_string=""
        while len(encoding)>0:
            cut_index=0
            huffman_tree_loc=huffman_tree
            while cut_index<len(encoding):
                if encoding[cut_index]=="0":
                    if huffman_tree_loc.left is not None:
                        huffman_tree_loc=huffman_tree_loc.left
                        cut_index+=1
                    else:
                        break
            
                elif encoding[cut_index]=="1": #1
                    if huffman_tree_loc.right is not None:
                        huffman_tree_loc=huffman_tree_loc.right
                        cut_index+=1
                    else:
                        break
            
            code=encoding[0:cut_index]
            # print("code: "+code+"; cut_index: "+str(cut_index)+"; new encoding: "+encoding[cut_index:])
            answer_string+=HuffmanCoding.get_key_of_val(code, code_dict, encode_original)
            encoding=encoding[cut_index:]
        
        print(f"{encode_original}- {answer_string}")
        print()
        return answer_string            




    ################# SUGGESTED HELPER FUNCTIONS ###################
    # The tests do not depend on these, so modify and use these however you want, or not at all
    ################################################################
    
    # Builds a priority queue from the characters in the input_string, where the priority is
    # based on how many times a character appears. Smaller counts should come off the pqueue first.
    @staticmethod
    def _generate_priority_queue(input_string:str)->PriorityQueue:
        p_queue=PriorityQueue()
        letter_freq=dict()
        for character in input_string:
            if character not in letter_freq.keys():
                letter_freq[character]=1
            else:
                letter_freq[character]+=1
        letter_freq = dict(sorted(letter_freq.items(), key=lambda x:x[1])) #searched this up online
        for letter in letter_freq.keys():
            p_queue.enqueue(letter_freq[letter], HuffmanNode(letter, letter_freq[letter])) #here- the value for every Huffman node is the letter!
        return p_queue

    def _get_letter_freq(input_string):
        l_f=dict()
        for character in input_string:
            if character not in l_f.keys():
                l_f[character]=1
            else:
                l_f[character]+=1
        return l_f
#100 percent!
    # Builds a Huffman tree based on a priority queue using the Huffman Algorithm.
    # Dequeue 2 items at a time from the pqueue, put them under a new node, then enqueue the new node.
    # Repeat until you have only 1 node. 
    @staticmethod
    def _generate_huffman_tree(pqueue:PriorityQueue)->HuffmanNode:

        while(pqueue.size()>1):
            dequeue1:HuffmanNode=pqueue.dequeue()
            dequeue2:HuffmanNode=pqueue.dequeue()
            h_node:HuffmanNode=HuffmanNode(None, 0) #every new node we create will have None as the string value for HuffmanNode
            h_node.weight=dequeue1.weight+dequeue2.weight
            h_node.left=dequeue1
            h_node.right=dequeue2
            pqueue.enqueue(h_node.weight, h_node)
        
        return pqueue.peek()


    @staticmethod
    def _format_string(string)->str:
        return string.replace("\n", " ")

    # Traverses the Huffman tree to find the binary codes for each character and returns
    # a dictionary of codes for each character
    # Tip: Don't forget to convert your 0s and 1s to strings to concatenate them!
    @staticmethod
    def _get_char_codes(huffman_tree_root:HuffmanNode, word:str="", codes_dictionary:dict=dict())->Dict:

        # if huffman_tree_root is None:
        #     return

        # if huffman_tree_root.left is not None:
        #     left=word+"0"       
        #     HuffmanCoding._get_char_codes(huffman_tree_root.left, left, codes_dictionary)
        #     if huffman_tree_root.left.value is not None:
        #         codes_dictionary[huffman_tree_root.left.value]=left

        # if huffman_tree_root.right is not None:
        #     right=word+"1"
        #     HuffmanCoding._get_char_codes(huffman_tree_root.right, right, codes_dictionary)
        #     if huffman_tree_root.right.value is not None:
        #         codes_dictionary[huffman_tree_root.right.value]=right
                

        # return codes_dictionary
    
        codes_dictionary = {}
        def traverse(node: "HuffmanNode", current_code: str):
            if node is None:
                return
            if node.value is not None:
                codes_dictionary[node.value] = current_code
            traverse(node.left, current_code + "0")
            traverse(node.right, current_code + "1")
        traverse(huffman_tree_root, "")
        return codes_dictionary
    

