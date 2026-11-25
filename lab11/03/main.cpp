#include <iostream>
#include <vector>

void dosome_1(const std::vector<int> &V){
	int s = 0; 
	
	for(auto &x : V){
		s+=x;
		x+=1;
	}
	std::cout << "sum = " << s << std::endl;
}

void dosome_2(std::vector<int> &V){
	int s = 0; 

	for(auto &x : V){
		s+=x;
		x+=1;
	}
	std::cout << "sum = " << s << std::endl;	
}

void dosome_3(const std::vector<int> V){
	int s = 0; 

	for(auto &x : V){
		s+=x;
		x+=1;
	}
	std::cout << "sum = " << s << std::endl;
}

void dosome_4(std::vector<int> V){
	int s = 0; 

	for(auto &x : V){
		s+=x;
		x+=1;
	}
	std::cout << "sum = " << s << std::endl;
}

int main(){
         std::vector<int> V = {1,2,3,4,5};

	dosome_1({2,3,1});
	dosome_2({2,3,1});
	dosome_3({2,3,1});
	dosome_4({2,3,1});
}