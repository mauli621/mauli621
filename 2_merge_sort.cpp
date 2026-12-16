
#include <iostream>
#include <vector>
using namespace std;

void merge(vector<int>& arr, int start, int mid, int end)
{
    vector<int> temp;

    int i = start;
    int j = mid + 1;

    // Compare elements from both halves
    while (i <= mid && j <= end)
    {
        if (arr[i] <= arr[j])
        {
            temp.push_back(arr[i]);
            i++;
        }
        else
        {
            temp.push_back(arr[j]);
            j++;
        }
    }

    // Copy remaining elements from left half
    while (i <= mid)
    {
        temp.push_back(arr[i]);
        i++;
    }

    // Copy remaining elements from right half
    while (j <= end)
    {
        temp.push_back(arr[j]);
        j++;
    }

    // Copy sorted elements back into original array
    for (int k = 0; k < temp.size(); k++)
    {
        arr[start + k] = temp[k];
    }
}

void mergeSort(vector<int>& arr, int start, int end)
{
    if (start < end)
    {
        int mid = start + (end - start) / 2;

        mergeSort(arr, start, mid);
        mergeSort(arr, mid + 1, end);

        merge(arr, start, mid, end);
    }
}

int main()
{
    vector<int> arr = {38, 27, 43, 10};

    int n = arr.size();

    mergeSort(arr, 0, n - 1);

    cout << "Sorted Array: ";

    for (int i = 0; i < arr.size(); i++)
    {
        cout << arr[i] << " ";
    }

    cout << endl;

    return 0;
}

