#include <iostream>
#include "box.hpp"

int main(){
	{
		int a = 1, b = 2;
		int *x = &a;
		int *y = &b;

		std::cout << " x = y" << std::endl;
		std:: cout << "a = "  << a << " b = "  <<b <<  "x = " << x << " y =  " << y << " *x = " << *x << " *y = " << *y << std::endl;
		x = y;
		std::cout << "a = "  << a << " b = "  <<b << "x = " << x << " y = "<< y <<" *x = " << *x << " *y = " << *y << std::endl; 
	}
	
	{
		int a = 1, b = 2;
		int *x = &a;
		int *y = &b;

		std::cout << "*x = *y" << std::endl;
		std:: cout <<  "a = "  << a << " b = "  <<b << "x = " << x << " y =  " << y << " *x = " << *x << " *y = " << *y << std::endl;
		*x = *y;
		std::cout << "a = "  << a << " b = "  <<b << "x = " << x << " y = "<< y << " *x = " << *x << " *y = " << *y << std::endl;
	}
	return 0;
}