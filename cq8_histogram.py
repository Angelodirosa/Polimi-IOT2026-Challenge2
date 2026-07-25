
import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]

#topic depth levels
A = [0, 154, 131, 154, 0]
B = [21, 172, 162, 179, 0]

#code to allign the bars and have file A and B near each other
w = 0.35
x_A = [i - w/2 for i in x]
x_B = [i + w/2 for i in x]

plt.grid(axis='y', linestyle='--', alpha = 0.7)
plt.bar(x_A, A, width=w, label='A.pcapng')
plt.bar(x_B, B, width=w, label='B.pcapng')

plt.xlabel('Number of topic layers')
plt.ylabel('Number of PUBLISH messages')
plt.title('Distribution of MQTT topic depth for local broker')
plt.xticks(x)
plt.legend()

plt.show()