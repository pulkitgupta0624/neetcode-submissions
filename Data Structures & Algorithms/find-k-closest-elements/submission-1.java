class Solution {
    public List<Integer> findClosestElements(int[] arr, int k, int x) {
        List<Integer> ans = new ArrayList<>();
        int n = arr.length;

        int idx = 0;
        for (int i=1; i<n; i++){
            if(Math.abs(arr[idx] - x) > Math.abs(arr[i] - x)){
                idx = i;
            }
        }

        int l = idx-1;
        int r = idx+1;

        ans.add(arr[idx]);

        while(ans.size() < k) {
            if(l>=0 && r<n){
                if(Math.abs(arr[l] - x) <= Math.abs(arr[r] - x)){
                    ans.add(arr[l]);
                    l--;
                }else {
                    ans.add(arr[r]);
                    r++;
                }
            } else if(l>=0){
                ans.add(arr[l]);
                l--;
            } else if(r<n) {
                ans.add(arr[r]);
                r++;
            }
        }

        Collections.sort(ans);

        return ans;
    }
}

