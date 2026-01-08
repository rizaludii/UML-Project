export class CourseController {
    private courses: any[] = []; // This will hold the course data temporarily

    public getAllCourses(req: any, res: any): void {
        res.json(this.courses);
    }

    public getCourseById(req: any, res: any): void {
        const courseId = req.params.id;
        const course = this.courses.find(c => c.id === courseId);
        if (course) {
            res.json(course);
        } else {
            res.status(404).send('Course not found');
        }
    }

    public createCourse(req: any, res: any): void {
        const newCourse = req.body;
        this.courses.push(newCourse);
        res.status(201).json(newCourse);
    }

    public updateCourse(req: any, res: any): void {
        const courseId = req.params.id;
        const index = this.courses.findIndex(c => c.id === courseId);
        if (index !== -1) {
            this.courses[index] = { ...this.courses[index], ...req.body };
            res.json(this.courses[index]);
        } else {
            res.status(404).send('Course not found');
        }
    }
}