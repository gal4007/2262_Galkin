#pragma once
#include "extbox.hpp"
#include "contents.hpp"

class package : public extbox, public contents {
public:
	package(double len, double wid, double hei, double thick, double pr, double fr):
		extbox(len,wid,hei,thick), contents(pr,fr){
	}
	double delivery_price();
	void addr();
};

double package::delivery_price(){
	return contents::delivery_price() + box::volume() * 0.02;
}

void package::addr(){
	extbox::addr();
	contents::addr();
}
