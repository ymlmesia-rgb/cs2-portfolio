#Define the list "supplies".
supplies = ["Glue", "Scissors", "Paper"]

#Display the list.
print (supplies)
  
#Add "Tape" to the end of the list.
supplies.append("Tape")

print(supplies)

#Insert "Markers" to index 1.
supplies.insert(1, "Markers")

print(supplies)

#Remove "Glue" from the list.
supplies.remove("Glue")

#Display the updated list.
print (supplies)

#Display the number of remaining elements in the list.
print ("The number of remaining supplies in the list is:", len(supplies))
