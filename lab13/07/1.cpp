#include <iostream>
#include "package.hpp"

int main(){
	package a(10,8,5,2,100,0.5);
	package *b = new package(10,8,5,2,100,0.5);
	std::cout << "&a = " << &a << " size = " << sizeof(a) << std::endl;
	a.addr();
	std::cout << "&b = " << b << " size = " << sizeof(*b) << std::endl;
	b->addr();
	box *x = b;
	extbox *y = b;
	contents *z = b;
	std::cout << "box* = " << x << std::endl;
	std::cout << "extbox* = " << y << std::endl;
	std::cout << "contents* = " << z << std::endl;
	std::cout << "a.delivery_price = " << a.delivery_price() << std::endl;
	std::cout << "z->delivery_price = " << z->delivery_price() << std::endl;
	delete b;
	return 0;
}
