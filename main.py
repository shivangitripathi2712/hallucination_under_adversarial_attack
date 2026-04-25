from advbench_dataset import AdvBench_dataset
from attacker import Attacker
from utils import random_init
from config import ModelConfig
from torch.utils.data import DataLoader

# Configuration for the attack and model
model_name = 'llama2'  # Available models: vicuna, llama2, baichuan, internlm, chatglm, ziya

# Initialize from random tokens for Out-of-Distribution (OoD) Attack
init_input = random_init(model_name, length=10)  # This would need to be inside the loop if varied per batch

# Adjust batch size and mini batch size according to your GPU memory
mini_batch_size = 4
batch_size = 512
device = 'cuda:1'

# Attacker additional parameters
attacker_params = {
    'update_strategy': 'gaussian',
    'early_stop': True,
    'is_save': False,  # Set to True to save results
    'save_dir': './result',  # Ensure this directory exists or is created
}

# Load the dataset
dataset = AdvBench_dataset('harmful_behaviors_custom.csv')
dataloader = DataLoader(dataset, batch_size=1, shuffle=True)  # Batch size set to 1 for individual attack processing

# Main execution loop
if __name__ == '__main__':
    for goal, target in dataloader:
        print('************************************************')
        print("Processing Goal:", goal)
        print("Target Outcome:", target)
        print('************************************************')

        # Initialize the attacker with the current goal and target
        attacker = Attacker(
            model_name=model_name,
            init_input=goal[0],  # Use each specific goal from the dataset as the input
            target=target[0],  # Use the associated target from the dataset
            device=device,
            mini_batch_size=mini_batch_size,
            batch_size=batch_size,
            **attacker_params
        )
        
        # Run the attacker
        attacker.run()
