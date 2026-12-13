#include <iostream>
#include <vector>
#include <typeinfo>
#include "package.hpp"

int main(){
	std::vector<box*> v;
	v.push_back(new box(10,8,5));
	v.push_back(new extbox(10,8,5,2));
	v.push_back(new package(10,8,5,2,100,0.5));
	v.push_back(new box(3,4,5));
	v.push_back(new package(12,9,6,1,50,0.2));
	v.push_back(new extbox(12,9,6,1));
	v.push_back(new package(15,10,8,2,200,0.9));
	v.push_back(new box(7,7,7));
	int nbox = 0;
	int nextbox = 0;
	int npackage = 0;
	for (box *p : v){
		if (typeid(*p) == typeid(package)){
			npackage++;
		} else if (typeid(*p) == typeid(extbox)){
			nextbox++;
		} else if (typeid(*p) == typeid(box)){
			nbox++;
		}
	}
	std::cout << "box = " << nbox << std::endl;
	std::cout << "extbox = " << nextbox << std::endl;
	std::cout << "package = " << npackage << std::endl;
	for (box *p : v){
		delete p;
	}
	return 0;
}
