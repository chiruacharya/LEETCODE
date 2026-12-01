class Solution {
    public int countKDifference(int[] nums, int k) {
        int c = 0;
        int n=nums.length;
        for (int i =0;i<n;i++){
            for(int j =i+1;j<nums.length;j++){
                if((nums[i]-nums[j]==k)|| (nums[i]-nums[j]== -k) ){
                    c++;
                }
            }
        }
        return c;
    }
}