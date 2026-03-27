# List's are type's array which we use in java and javascript or in other programming languages
uni = ['Iqra University' , 'Ned University' , 'Sir Syed University' , 'Usman University'];
# Printing First Value Of The Array/List
print(uni[2]);
# With This Method List 0 index and Third Index Will Not Rendered
print(uni[1:3]);
# To Add New Item In The Array It will Adjust in the last
uni.append("Karachi University");
print(uni);
# Now If We Want to add something in the middle of an array we were using an insert function
uni.insert(2,"Indus University");
print(uni);
# To Remove Something From The List Use Remove Method
uni.remove("Ned University");
# print(uni);
# And Adding Ned University Using Insert Method
uni.insert(1,"Ned University");
# If We Want To Remove Something According To It's Index
uni.pop(2);