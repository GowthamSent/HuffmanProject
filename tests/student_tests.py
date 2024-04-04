from unittest import TestCase

from huffman import HuffmanCoding
from huffman_node import HuffmanNode

class StudentHuffmanTests(TestCase):
    def setUp(self) -> None:
        return super().setUp()    

    def test_encode_decode(self):
        #encode
        self.assertTrue((HuffmanCoding.encode("giraffe"))[1]=="110111000111010010")
        
        #decode
        pq=HuffmanCoding._generate_priority_queue("giraffe")
        pq_tree=HuffmanCoding._generate_huffman_tree(pq)
        self.assertTrue(HuffmanCoding.decode(pq_tree,"110111000111010010"),"giraffe")