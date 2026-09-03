---
type: rss-capture
created: 2026-09-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://developer.nvidia.com/blog/the-modern-cuda-toolbox-in-practice-a-step-by-step-optimization-walkthrough/
published: "2026-09-02T17:16:06Z"
---

# The Modern CUDA Toolbox in Practice: A Step-by-Step Optimization Walkthrough

> Nguồn: https://developer.nvidia.com/blog/the-modern-cuda-toolbox-in-practice-a-step-by-step-optimization-walkthrough/ · 📅 2026-09-02T17:16:06Z

Developer Tools & Techniques 
 The Modern CUDA Toolbox in Practice: A Step-by-Step Optimization Walkthrough 
 Sep 02, 2026 
 By Nicolas Blin 
 
 
 
 Discuss (0) 
 
 
 
 
 
 L 
 T 
 F 
 R 
 E 
 
 AI-Generated Summary 
 NVIDIA CCCL introduces a modern launch API and indexing model that distinguishes global and block-level coordinates, eliminating out-of-bounds shared-memory accesses caught by Compute Sanitizer . 
 Replacing hand-written kernels with CUB device and block-level primitives reduces median computation from 2.1 seconds to 773 microseconds per image, a 2,717x speedup. 
 CCCL pooled cuda::device_buffer containers backed by cuda::device_memory_pool_ref remove allocation overhead, cutting total pipeline time by 2.6x. 
 Allocating host data in cuda::host_buffer pinned memory accelerates host-to-device transfers 10x, dropping the full three-image run to ~25 ms. 
 Assigning each OpenMP thread its own cuda::stream and using asynchronous cuda::copy_bytes overlaps kernels and transfers across streams, achieving a final 23 ms runtime — 300x faster than the original 6.8 s. 
 Next Steps 
 Try the code examples to reproduce the optimizations. 
 Run the Google Colab notebook for a hands-on environment. 
 Watch the YouTube class for detailed instruction on the CUDA Developer's Toolbox. 
 
 Powered by NVIDIA Nemotron. AI-generated content may summarize information incompletely. Verify important information. Learn more 
 
 NVIDIA CUDA remains the foundation of GPU-accelerated computing, powering everything from scientific simulations to large-scale AI training. 
 But writing correct, maintainable, and performant CUDA code can be challenging: memory bugs hide in plain sight, performance bottlenecks can be invisible without the right instrumentation, and hand-rolled GPU algorithms rarely match the efficiency of optimized libraries. Fortunately, the modern CUDA toolchain has matured significantly, and many of these challenges now have straightforward solutions. 
 In this blog post, we will walk through the tools NVIDIA offers to debug, benchmark, and improve your code. With only small line changes each time, we are going to make the example code safer, easier to maintain, and faster. 
 Across six incremental steps, this post will cover: 
 How to easily find indexing bugs by adopting the modern CCCL API and Compute Sanitizer 
 How to improve Nsight Systems benchmarks with NVTX 
 How to use CUB’s optimized algorithms at the block and device level 
 How to manage GPU memory through pooled containers 
 How to speed up host-to-device transfers with pinned containers 
 How to parallelize GPU work by giving each thread its own stream and asynchronous transfers 
 As a companion to this blog post, we provide the code and the option to run on Google Colab . 
 Starting point: An image processing pipeline example 
 From an input stream of red, green, and blue images, start by transferring the data from the CPU to the GPU. Then convert those from RGB to grayscale. 
 Figure 1. The first part of the image-processing pipeline. First, copy the RGB images from host to device, then convert them from RGB to grayscale 
 Then, for each 32 by 32 pixel tile in the image, compute the median by sorting the pixels and selecting the middle value. Finally, copy the median of each tile back to the CPU. 
 Figure 2. The second part of the image-processing pipeline: Divide each grayscale image into 32-by-32-pixel tiles, sort the pixels in each tile to select its median, then copy the median values from device to host 
 The base code example 
 Below is the full starting code. Each step in this post improves on it. 
 #define CUDA_CHECK_ERROR (call) do { \ cudaError_t err = call; \ if (err != cudaSuccess) { \
 std::cerr << "CUDA error in " << __FILE__ << " at line " << __LINE__ << ": " \
 << cudaGetErrorString(err) << std::endl; \
 std::exit(EXIT_FAILURE); \
 } \
} while ( 0 ) // Alias for an image pixel using pixel_t = uint8_t ; // Kernel converting the red, green and blue images into a single gray image __global__ void computeRGBToGray ( const pixel_t* d_image_r, const pixel_t* d_image_g, const pixel_t* d_image_b, pixel_t* d_image_gray, int width, int height) { // Compute the thread global index in the grid const int x = threadIdx.x + blockIdx.x * blockDim.x; const int y = threadIdx.y + blockIdx.y * blockDim.y; // Boundary check selecting only threads within the image boundary if (x < width && y < height) { // Compute the thread index in the image const int i = x + y * width; // Convert from rgb to grayscale and store the result in global memory d_image_gray[i] = static_cast <pixel_t>( 0.299f * d_image_r[i] + 0.587f * d_image_g[i] + 0.114f * d_image_b[i]);
 }
} // Kernel computing the median of each tile in the grayscale image template < int TILE_WIDTH, int HISTO_SIZE> __global__ void computeMedian (pixel_t *d_image_gray, pixel_t *d_median, int width, int height) { // Compute the thread global index in the grid const int x = threadIdx.x + blockIdx.x * blockDim.x; const int y = threadIdx.y + blockIdx.y * blockDim.y; // Boundary check selecting only threads within the image boundary if (!(x < width && y < height)) return ; // Allocate the shared memory in which we will store the tile __shared__ pixel_t tile[TILE_WIDTH * TILE_WIDTH]; // Compute the thread index in the image const int index = x + y * width; // Load the tile's grayscale value from global memory into shared memory tile[index] = d_image_gray[index]; // Synchronize to make sure all threads have loaded their data __syncthreads (); // Sort the tile array using a single threaded bubble sort if (threadIdx.x == 0 && threadIdx.y == 0 ) { for ( int i = 0 ; i < TILE_WIDTH * TILE_WIDTH; ++i) for ( int j = i + 1 ; j < TILE_WIDTH * TILE_WIDTH; ++j) if (tile[i] > tile[j])
 cuda::std:: swap (tile[i], tile[j]); // Each thread block stores the median, found in the middle index after sorting, in the global median array const int medianIndex = (TILE_WIDTH * TILE_WIDTH) / 2 ;
 d_median[blockIdx.x + blockIdx.y * gridDim.x] = tile[medianIndex];
 }
} int main () { // Define all the example constants constexpr auto TILE_WIDTH = 32 ; constexpr auto HISTO_SIZE = 256 ; constexpr auto NB_TILE_X = 250 ; constexpr auto NB_TILE_Y = NB_TILE_X; constexpr auto IMAGE_LENGTH = TILE_WIDTH * NB_TILE_X; constexpr auto IMAGE_SIZE = IMAGE_LENGTH * IMAGE_LENGTH; constexpr auto NB_IMAGES = 3 ; constexpr auto INIT_VALUE = 4 ; // Allocate the CPU memory to store the images tiles medians and for the red, green, blue and grayscale images std::vector<std::vector<pixel_t>> h_images_r(NB_IMAGES, std::vector<pixel_t>(IMAGE_SIZE, 4 ));
 std::vector<std::vector<pixel_t>> h_images_g(NB_IMAGES, std::vector<pixel_t>(IMAGE_SIZE, 4 ));
 std::vector<std::vector<pixel_t>> h_images_b(NB_IMAGES, std::vector<pixel_t>(IMAGE_SIZE, 4 ));
 std::vector<std::vector<pixel_t>> h_images_gray(NB_IMAGES, std::vector<pixel_t>(IMAGE_SIZE, 0 ));
 std::vector<std::vector<pixel_t>> h_medians(NB_IMAGES, std::vector<pixel_t>(NB_TILE_X * NB_TILE_Y)); // Run the image processing pipeline for each image, in parallel #pragma omp parallel for for ( int i = 0 ; i < NB_IMAGES; ++i)
 {
 pixel_t *d_image_r, *d_image_g, *d_image_b, *d_image_gray, *d_median; // Allocate the GPU memory for each container CUDA_CHECK_ERROR (cudaMalloc(&d_image_r, IMAGE_SIZE * sizeof (pixel_t))); CUDA_CHECK_ERROR (cudaMalloc(&d_image_g, IMAGE_SIZE * sizeof (pixel_t))); CUDA_CHECK_ERROR (cudaMalloc(&d_image_b, IMAGE_SIZE * sizeof (pixel_t))); CUDA_CHECK_ERROR (cudaMalloc(&d_image_gray, IMAGE_SIZE * sizeof (pixel_t))); CUDA_CHECK_ERROR (cudaMalloc(&d_median, (NB_TILE_X * NB_TILE_Y) * sizeof (pixel_t))); // Copy the memory of each container from CPU to GPU CUDA_CHECK_ERROR (cudaMemcpy(d_image_r, h_images_r[i].data(), IMAGE_SIZE * sizeof (pixel_t), cudaMemcpyHostToDevice)); CUDA_CHECK_ERROR (cudaMemcpy(d_image_g, h_images_g[i].data(), IMAGE_SIZE * sizeof (pixel_t), cudaMemcpyHostToDevice)); CUDA_CHECK_ERROR (cudaMemcpy(d_image_b, h_images_b[i].data(), IMAGE_SIZE * sizeof (pixel_t), cudaMemcpyHostToDevice)); // Launch a GPU kernel to convert the RGB images to grayscale dim3 blockSize(TILE_WIDTH, TILE_WIDTH);
 dim3 gridSize(cuda:: ceil_div (IMAGE_LENGTH, blockSize.x), cuda:: ceil_div (IMAGE_LENGTH, blockSize.y));
 computeRGBToGray<<<gridSize, blockSize>>>(d_image_r, d_image_g, d_image_b, d_image_gray, IMAGE_LENGTH, IMAGE_LENGTH); CUDA_CHECK_ERROR (cudaGetLastError()); // Launch the GPU kernel to compute the median of every tile in the image computeMedian<TILE_WIDTH, HISTO_SIZE><<<gridSize, blockSize>>>(d_image_gray, d_median, IMAGE_LENGTH, IMAGE_LENGTH); CUDA_CHECK_ERROR (cudaGetLastError()); // Copy the GPU median memory back to the CPU CUDA_CHECK_ERROR (cudaMemcpy(h_medians[i].data(), d_median, (NB_TILE_X * NB_TILE_Y) * sizeof (pixel_t), cudaMemcpyDeviceToHost)); // Free the GPU memory CUDA_CHECK_ERROR (cudaFree(d_image_r)); CUDA_CHECK_ERROR (cudaFree(d_image_g)); CUDA_CHECK_ERROR (cudaFree(d_image_b)); CUDA_CHECK_ERROR (cudaFree(d_image_gray)); CUDA_CHECK_ERROR (cudaFree(d_median));
 } return 0 ;
} This code starts by defining two kernels: 
 computeRGBToGray loads the values of the red, green, and blue input images to convert and write them to the grayscale output image. 
 computeMedian computes the median of each tile of an input grayscale image. Each thread block loads the tile from global memory to shared memory. Then, a single thread is used to sort the array and write the value found at the middle index, corresponding to the median, in the global output median array. 
 In the main, after defining the constants used for the example, the CPU memory is allocated for each image and for the medians. 
 The image processing pipeline is then run for each of the three images, in parallel, using OpenMP. The pipeline starts by allocating the required memory on the GPU before transferring the data from the CPU to the GPU. The two kernels to convert from RGB to grayscale and to compute the median are launched afterward. Finally, we copy back the median results to the CPU before freeing the memory. 
 This code has several flaws that will be addressed, step by step. 
 1. Compute Sanitizer and the CCCL API: Find bugs easily and write safer code 
 Let’s start by running the code. 
 code_steps$ ./build/0_base_error_example
CUDA error in 0_base_error_example.cu at line 105: an illegal memory access was encountered 
 While the code has some error checking in it, when you get an error message like this “illegal memory access,” you should start by using compute-sanitizer to investigate further. 
 Using Compute Sanitizer , the NVIDIA functional correctness checking suite, we can directly identify a bug that can be hard to spot: 
 $ compute-sanitizer ./build/0_base_error_example 
========= COMPUTE-SANITIZER
========= Invalid __shared__ write of size 1 bytes
========= at void computeMedian<(int)32, (int)256>(unsigned char *, unsigned char *, int, int)+0x170 in 0_base_error_example.cu:55
========= by thread (0,3,0) in block (20,0,0)
========= Access at 0x6440 is out of bounds 
 Running the above directly shows that the code suffers from an out-of-bound shared write at line 55 of 0_base_error_example.cu . 
 tile[index] = d_image_gray[index]; 
 The line incorrectly loads data in shared memory, using a global index. Since shared memory is defined at the thread block level, we need to change the indexing. To avoid indexing mistakes, a new API was introduced in CCCL to distinguish global and block-level indexing. To use it, you first need to launch your kernel using the new cuda::launch API: 
 auto config = cuda::make_config(cuda::block_dims(...), cuda::grid_dims(...));
cuda::launch(stream, config, kernel_name<decltype(config)>, input) 
 Then, using the new indexing API inside the kernel: 
 template <typename Configuration>
__global__ void kernel_name(Configuration config, ...) {
 // Retrieve and expand each global index
 const auto [x, y, z] = cuda::gpu_thread.index(cuda::grid, config);

 // Retrieve the block index structure (containing block_idx.x, .y, .z)
 const auto block_idx = cuda::gpu_thread.index(cuda::block, config);
} 
 Without using compute-sanitizer or the new API, this mistake could also have been directly spotted by using cuda::std::span or its n-dimensional variant cuda::std::mdspan instead of raw pointers. cuda::std::span and cuda::std::mdspan are non-owning views over contiguous memory and are useful to abstract the exact container away. Accessing data through spans is safer than through raw pointers in part because in debug mode, out-of-bounds accesses will trigger an assertion. 
 The kernel should be updated as: 
 // Alias for a 2-dimensional mdspan
template <typename T>
using span_2d = cuda::std::mdspan<T, cuda::std::dims<2>>;

template <typename Configuration>
__global__ void computeMedian(..., span_2d<const pixel_t> d_image_gray, ...) 
 If you run the code with these changes you’ll get something like the following: 
 $ ./build/1_span 
libcudacxx/include/cuda/std/__mdspan/mdspan.h:436: operator(): block: [16,0,0], thread: [0,30,0] Assertion `mdspan: operator() out of bounds access` failed. 
 Memory accesses in shared memory should also be protected by using a cuda::shared_memory_mdspan as in the following snippet: 
 __shared__ pixel_t shared[TILE_WIDTH * TILE_WIDTH];
cuda::shared_memory_mdspan tile_2d(shared, TILE_WIDTH, TILE_WIDTH); 
 Now you can run and everything should execute properly without errors. 
 Using the new launch API and its indexing mechanism, spans over raw pointers, and compute-sanitizer, out-of-bounds accesses either do not happen or are caught right away. For more information on compute-sanitizer, see Efficient CUDA Debugging: How to Hunt Bugs with NVIDIA Compute Sanitizer . 
 2. Nsight Systems and NVTX: Benchmark your code properly 
 Now the code is bug-free, it is ready to be benchmarked using NVIDIA Nsight Systems. It allows you to visualize the program timeline: know when each function is called and for how long. 
 To make the timeline visualization easier, we wrap every interesting code section using NVTX: 
 void image_compute(...)
{
 // NVTX range for the scope of the whole function
 nvtx3::scoped_range fun_scope("Image compute");

 // NVTX range that is pushed and then popped for a specific code section
 nvtxRangePushA("Kernel median");

 // Launch the GPU kernel to compute the median of every tile in the image
 ...

 // Pop the range at the end of the specific code section
 nvtxRangePop();
} 
 Which yields the following result: 
 Figure 3. The initial Nsight Systems timeline with NVTX annotations. Median-computation kernels dominate the profile, accounting for nearly all GPU activity and most of the 6.8-second image-processing duration 
 In the GPU hardware (CUDA HW) section of the profiler output in Figure 3, above, it is reported that the GPU is mainly busy with kernels (98.5% of the GPU time) while the memory operations only take 1.5% of the GPU time. 
 Of the two kernels, the one c
