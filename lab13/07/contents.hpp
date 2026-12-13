#pragma once
#include <iostream>

class contents {
protected:
	double price;
	double fragility;
public:
	contents(double p, double f) :
		price(p), fragility(f){
	}
	virtual ~contents(){
	}
	virtual double delivery_price();
	void addr();
};

double contents::delivery_price() {
	return price * 0.1 * (1 + fragility);
}

void contents::addr() {
	std::cout << "this = " << this 
	          << ", &price = " << &price 
	          << ", &fragility = " << &fragility << std::endl;
}
