class rational{
private:
	long long nom;
	unsigned long long denom;
public:
	rational():
		nom(0), denom(1){
	}
	rational(long long a):
		nom(a), denom(1){
	}
	rational(long long a, long long b):
		nom(a), denom(b){
	}
	rational(const rational& r):
		nom(r.nom), denom(r.denom){
	}

};