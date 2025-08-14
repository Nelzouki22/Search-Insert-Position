# تعريف الكلاس المطلوب من قبل منصة LeetCode
class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        """
        هذه الدالة تبحث عن مكان target في المصفوفة nums.
        إذا كان موجودًا، ترجع موقعه.
        إذا لم يكن موجودًا، ترجع الموقع الذي يمكن إدراجه فيه.
        """
        left, right = 0, len(nums) - 1
        
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid  # وجدناه
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        
        # إذا لم نجده، left سيكون الموقع الصحيح للإدراج
        return left


# ----------------------
# مثال للتجربة خارج المنصة
nums1 = [1, 3, 5, 6]
target1 = 5
print("المؤشر =", Solution().searchInsert(nums1, target1))  # الناتج: 2

nums2 = [1, 3, 5, 6]
target2 = 2
print("المؤشر =", Solution().searchInsert(nums2, target2))  # الناتج: 1

nums3 = [1, 3, 5, 6]
target3 = 7
print("المؤشر =", Solution().searchInsert(nums3, target3))  # الناتج: 4
