// Integer supersolution for the unrestricted higher-section transfer.
// Input lines: short side, long side, fugacity numerator (over 10000), steps.
#include <algorithm>
#include <bit>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

using U = std::uint64_t;
using namespace std;

constexpr U scale = 10000000000ULL;
constexpr U bound = 100000000000000ULL;
constexpr U denom = 10000;

U advance_mask(int m, int r, U z, int steps) {
    const int d=m*r;
    if (!(2<=m && m<=r && d<=18 && z>0 && z<denom && steps>=1 && steps<=30))
        throw invalid_argument("case");
    const unsigned size=1u<<d;
    const unsigned aux=size<<m;
    vector<U> data(2*aux);
    auto keep=[](unsigned i) {
        int w=popcount(i);
        return w>=4 && !(w%2);
    };
    for(unsigned i=0;i<size;i++) if(keep(i)) data[i]=scale;
    auto up=[z](U v){return (v*z+denom-1)/denom;};
    for(int n=0;n<steps;n++) {
        for(int i=0;i<d;i++) {
            const unsigned x=1u<<i, y=size<<(i%m), mask=x|y|aux;
            const bool down=i<d-m, right=i%m!=m-1;
            for(unsigned b=0;b<aux;b++) if(!(b&mask)) {
                // x: axial, y: next row, aux: next column of this row
                auto *a=data.data()+b;
                U empty=a[0], one=a[x]+a[y]+a[aux];
                U two=a[x|y]+a[x|aux]+a[y|aux];
                // All old values are <= bound by induction; sums and products fit.
                U f=empty+up(two), g=up(one), h=up(empty);
                if(max({f,g,h})>bound) throw overflow_error("working bound");
                a[0]=f;
                a[x]=g; a[y]=down?g:0; a[aux]=right?g:0;
                a[x|y]=down?h:0; a[x|aux]=right?h:0;
                a[y|aux]=(down&&right)?h:0; a[mask]=0;
            }
        }
        for(unsigned i=0;i<size;i++) if(!keep(i)) data[i]=0;
        if(*max_element(data.begin()+size,data.end())!=0)
            throw logic_error("seam");
    }
    return *max_element(data.begin(),data.begin()+size);
}

int main(){
    int m,r,k;
    U z;
    while(cin>>m>>r>>z>>k) {
        U out=advance_mask(m,r,z,k);
        cout<<m<<" "<<r<<" "<<z<<" "<<k<<" "<<out<<" "<<scale<<" "<<(out<scale?"PASS":"UNPROVED")<<endl;
        if(out>=scale) return 1;
    }
}
