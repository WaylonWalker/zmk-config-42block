// The gallery rasterizer is a standalone translation unit. Keep its software
// projection and shading while supplying a separate CLI within this directory.
// The unused upstream entry point relies on main's implicit return.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main native_gallery_main
#include "../native-gallery-ci/raster.cpp"
#undef main
#pragma GCC diagnostic pop
#include <stdexcept>

int main(int argc, char** argv) {
    try {
        constexpr int fields = 7; // path, RGB, XYZ translation
        if (argc < 2 + fields || (argc - 2) % fields != 0) {
            throw std::runtime_error("expected mode and one or more path/RGB/XYZ groups");
        }
        std::vector<Tri> triangles;
        for (int i = 2; i < argc; i += fields) {
            const V color = {std::stod(argv[i + 1]), std::stod(argv[i + 2]), std::stod(argv[i + 3])};
            const V shift = {std::stod(argv[i + 4]), std::stod(argv[i + 5]), std::stod(argv[i + 6])};
            auto part = read(argv[i], color);
            for (auto& triangle : part) {
                for (auto& vertex : triangle.p) {
                    vertex = vertex + shift;
                }
            }
            triangles.insert(triangles.end(), part.begin(), part.end());
        }

        constexpr V up = {0, 0, 1};
        constexpr V iso = {1, -1, 1};
        if (std::string(argv[1]) == "exploded") {
            render(triangles, iso, up, "exploded.ppm", 1600, 950);
            return 0;
        }
        render(triangles, {0, 0, 1}, {0, 1, 0}, "top.ppm", 1600, 850);
        render(triangles, {0, 0, -1}, {0, 1, 0}, "underside.ppm", 1600, 850);
        render(triangles, {0, -1, 0}, up, "front.ppm", 1600, 850);
        render(triangles, {0, 1, 0}, up, "rear.ppm", 1600, 850);
        render(triangles, iso, up, "iso.ppm", 1600, 950);
        return 0;
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
