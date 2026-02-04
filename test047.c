int search(arr,int low, int high, int x) 
{ 
      if(high>=low){
        int mid = low+(high-low)/2;

        if(arr[mid]=x)
            return mid;
        if(arr[mid]<x)
            return search(arr,mid+1,high,x);
        return search(arr,low,mid-1,x);
      }
      return -1;
}

void sort(int arr[],int n){
    for(int i=0;i<n-1;i++){
        int min=arr[i];
        for(int j=i+1;j<n;j++){
            if(arr[min]<arr[j]){
                min=j;
            }
        } 
        int temp=arr[i];
        arr[i]=arr[min];
        arr[min]=temp;

}}

int main(){
    int n;
    scanf("%d",&n);
    int arr[n];
    for(int i=0;i<n;i++){
        scanf("%d",&arr[i]);
    }
    sort(arr,n);
    int x;
    scanf("%d",&x);
    int result=search(arr,0,n-1,x);
    if(result==-1)
        printf("Element not found");
    else
        printf("Element found at index %d",result);
    return 0;
    




}