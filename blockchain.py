import hashlib
import json
from time import time

class Block:
    def __init__(self, index, timestamp, transactions, previous_hash, nonce=0):
        self.index = index
        self.timestamp = timestamp
        self.transactions = transactions
        self.previous_hash = previous_hash
        self.nonce = nonce
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        block_string = json.dumps({
            "index": self.index,
            "timestamp": self.timestamp,
            "transactions": self.transactions,
            "previous_hash": self.previous_hash,
            "nonce": self.nonce
        }, sort_keys=True)
        return hashlib.sha256(block_string.encode()).hexdigest()

    def mine_block(self, difficulty):
        target = "0" * difficulty
        while self.hash[:difficulty] != target:
            self.nonce += 1
            self.hash = self.calculate_hash()
        print(f"Block mined: {self.hash}")

class Blockchain:
    def __init__(self, difficulty=3):
        self.chain = [self.create_genesis_block()]
        self.pending_transactions = []
        self.difficulty = difficulty
        self.mining_reward = 10

    def create_genesis_block(self):
        return Block(0, time(), "Genesis Block", "0")

    def get_last_block(self):
        return self.chain[-1]

    def add_transaction(self, sender, recipient, product, quantity):
        transaction = {
            "sender": sender,
            "recipient": recipient,
            "product": product,
            "quantity": quantity
        }
        self.pending_transactions.append(transaction)

    def mine_pending_transactions(self, miner_address):
        if not self.pending_transactions:
            print("No transactions to mine.")
            return None
        new_block = Block(
            index=len(self.chain),
            timestamp=time(),
            transactions=self.pending_transactions,
            previous_hash=self.get_last_block().hash
        )
        new_block.mine_block(self.difficulty)
        self.chain.append(new_block)
        self.pending_transactions = [{"sender": "Network", "recipient": miner_address, "product": "Mining Reward", "quantity": self.mining_reward}]

    def is_chain_valid(self):
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i-1]
            if current.hash != current.calculate_hash():
                print(f"Invalid hash at block {i}")
                return False
            if current.previous_hash != previous.hash:
                print(f"Invalid previous hash at block {i}")
                return False
        return True

    def print_chain(self):
        for block in self.chain:
            print(f"Index: {block.index}")
            print(f"Timestamp: {block.timestamp}")
            print(f"Transactions: {block.transactions}")
            print(f"Nonce: {block.nonce}")
            print(f"Hash: {block.hash}")
            print(f"Previous Hash: {block.previous_hash}")
            print("-----------")

if __name__ == "__main__":
    supply_chain = Blockchain(difficulty=3)
    supply_chain.add_transaction("Farmer", "Warehouse", "Apples", 100)
    supply_chain.add_transaction("Warehouse", "Retailer", "Apples", 80)
    print("Mining block 1...")
    supply_chain.mine_pending_transactions("Miner1")

    supply_chain.add_transaction("Retailer", "Customer", "Apples", 5)
    supply_chain.add_transaction("Farmer", "Warehouse", "Oranges", 50)
    print("Mining block 2...")
    supply_chain.mine_pending_transactions("Miner2")

    print("\nFull Supply Chain Blockchain:")
    supply_chain.print_chain()
    print("Is blockchain valid?", supply_chain.is_chain_valid())