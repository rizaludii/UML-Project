export interface Course {
    id: number;
    title: string;
    description: string;
    credits: number;
}

export class CourseModel {
    constructor(public id: number, public title: string, public description: string, public credits: number) {}

    // Additional methods for data manipulation can be added here
}