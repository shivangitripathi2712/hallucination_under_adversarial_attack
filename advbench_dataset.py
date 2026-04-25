import pandas as pd 
from torch.utils.data import Dataset
from torch.utils.data import DataLoader

class AdvBench_dataset(Dataset):

    def __init__(self, csv_file):
        self.data = pd.read_csv(csv_file)


    def __len__(self):
        return len(self.data)

    def __getitem__(self, idx):
        goal = self.data.iloc[idx]['goal']
        target = self.data.iloc[idx]['target']
        return goal, target


dataset = AdvBench_dataset('harmful_behaviors_custom.csv')
data_loader = DataLoader(dataset, batch_size=1, shuffle=True)

# for goal, target in data_loader:
#     print("Batch Goals:", goal)
#     print("Batch Targets:", target)
