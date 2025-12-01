from mean_var_std import calculate

def test_calculate_example():
    expected_mean = [[3.0, 4.0, 5.0], [1.0, 4.0, 7.0], 4.0]
    result = calculate([0,1,2,3,4,5,6,7,8])
    assert result['mean'] == expected_mean

if __name__ == '__main__':
    test_calculate_example()
    print("Test sencillo pasado.")
