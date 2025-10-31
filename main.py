import numpy as np

np.random.seed(42)

puppies = np.array([1, 0, 1, 1, 1, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1])

print("Population Statistics:")
print("Proportion with blue eyes (mean):", puppies.mean())
print("Standard Deviation:", puppies.std())
print("Variance:", puppies.var())

def simulate_sampling_distribution(sample_size, num_samples=10000):
    sample_props = []
    for _ in range(num_samples):
        sample = np.random.choice(puppies, sample_size, replace=True)
        sample_props.append(sample.mean())
    sample_props = np.array(sample_props)
    
    print(f"\nSampling Distribution with size {sample_size}")
    print("Mean:", sample_props.mean())
    print("Standard Deviation:", sample_props.std())
    print("Variance:", sample_props.var())
    return sample_props
    
sample_props_5 = simulate_sampling_distribution(sample_size=5)

sample_props_20 = simulate_sampling_distribution(sample_size=20)

twenty_sample_props = []
for _ in range(10000):
    sample = np.random.choice(puppies, 20, replace=True)
    twenty_sample_props.append(sample.mean())
twenty_sample_props = np.array(twenty_sample_props)

print("\nExplicit Sampling Block for size 20:")
print("New Mean:", twenty_sample_props.mean())
print("New Standard Deviation:", twenty_sample_props.std())
print("New Variance:", twenty_sample_props.var())