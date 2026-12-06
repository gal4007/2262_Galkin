#include <iostream>
#include "box.hpp"

box b(10,8,5);

int main(){
	box a = box(10,8,5);
	
	box *c = new box(10,8,5);
	
	a.print_adress();
        b.print_adress();
	c->print_adress();

	delete c;
	return 0;
}