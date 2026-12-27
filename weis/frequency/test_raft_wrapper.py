import unittest

import numpy as np
import numpy.testing as npt

from weis.frequency.raft_wrapper import split_variable_ballast


class TestVariableBallast(unittest.TestCase):
    def test_split(self):
        """FloatingSE gives the height from the bottom of the first tank with water to the surface of the water."""
        grid = np.array([[0.0, 0.1], [0.1, 0.4], [0.5, 0.9]])  # permanent ballast, and two tanks with a gap between them
        rho = np.array([5000.0, 1025.0, 1025.0])
        for height, fill in ((0.0, [0.0, 0.0]), (0.2, [0.2, 0.0]), (0.3, [0.3, 0.0]), (0.6, [0.3, 0.2]), (0.8, [0.3, 0.4])):
            npt.assert_allclose(split_variable_ballast(grid, rho, height), [0.0] + fill, atol=1e-14)

    def test_no_water(self):
        npt.assert_equal(split_variable_ballast(np.array([[0.0, 0.2]]), np.array([5000.0]), 0.0), [0.0])


if __name__ == "__main__":
    unittest.main()
